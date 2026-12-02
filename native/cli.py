#!/usr/bin/env python3
"""Study Keys agent CLI: the same MCP operations, without client configuration."""
import argparse
import base64
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

MAX_INPUT = 650000


class Failure(Exception):
    def __init__(self, code, message, status=1, hint=None):
        self.code, self.message, self.status, self.hint = code, message, status, hint


def emit(value):
    print(json.dumps(value, ensure_ascii=False, separators=(',', ':')))


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Failure('invalid_arguments', message, 2, 'Run study-keys --help or study-keys schema TOOL.')


def skill_text():
    archive = Path(__file__).resolve().parent
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as bundle:
            return bundle.read('SKILL.md').decode('utf8')
    return (archive.parent / 'skills/study-keys/SKILL.md').read_text()


def definitions():
    from mcp_server import TOOLS
    return TOOLS


def decode(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Duplicate JSON key: ' + key)
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=pairs, parse_constant=lambda value: (_ for _ in ()).throw(ValueError('Non-finite JSON number: ' + value)))


def invoke(launcher, name, arguments):
    messages = [
        {'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2025-11-25', 'capabilities': {}, 'clientInfo': {'name': 'study-keys-cli', 'version': '1'}}},
        {'jsonrpc': '2.0', 'method': 'notifications/initialized'},
        {'jsonrpc': '2.0', 'id': 2, 'method': 'tools/call', 'params': {'name': name, 'arguments': arguments}},
    ]
    if not launcher.is_file():
        raise Failure('companion_missing', 'Study Keys MCP launcher is not installed: ' + str(launcher), 3, 'Install the local companion from Study Keys setup. CLI-only installation does not register Chrome.')
    try:
        # Spool both directions to private temporary files. Large initialize /
        # drawing replies cannot deadlock a small OS pipe while stdin is sent.
        with tempfile.TemporaryFile() as incoming, tempfile.TemporaryFile() as outgoing, tempfile.TemporaryFile() as diagnostics:
            incoming.write(('\n'.join(json.dumps(m) for m in messages) + '\n').encode('utf8')); incoming.seek(0)
            result = subprocess.run([str(launcher)], stdin=incoming, stdout=outgoing, stderr=diagnostics, timeout=90)
            outgoing.seek(0)
            raw = outgoing.read(64 * 1024 * 1024 + 1)
            if len(raw) > 64 * 1024 * 1024: raise Failure('invalid_response', 'Companion response exceeds 64 MB; mutation outcome may be unknown.', 5)
            try: result.stdout = raw.decode('utf8')
            except UnicodeDecodeError: raise Failure('invalid_response', 'Companion output is not UTF-8; mutation outcome may be unknown.', 5)
    except subprocess.TimeoutExpired:
        raise Failure('outcome_unknown', 'Companion timed out. A mutation may have completed.', 5, 'Read get_study_run and retry with the identical requestId and arguments; never blindly create a second run.')
    except OSError as error:
        raise Failure('companion_unavailable', str(error), 3, 'Check launcher permissions, Python 3.11+, and reinstall the companion.')
    if result.returncode:
        raise Failure('companion_failed', 'Companion exited with status ' + str(result.returncode), 3, 'Run the MCP launcher directly to inspect its diagnostic stderr; check companion setup.')
    try:
        replies = [json.loads(line) for line in result.stdout.splitlines()]
        if any(not isinstance(reply, dict) for reply in replies): raise ValueError('Non-object reply')
        initialized = next(r for r in replies if r.get('id') == 1)
        reply = next(r for r in replies if r.get('id') == 2)
        if not isinstance(initialized.get('result'), dict) or initialized.get('error'):
            raise ValueError('MCP initialization failed')
        if reply.get('error'):
            raise Failure('mcp_error', reply['error'].get('message', 'MCP request failed'))
        value = reply['result']
        if not isinstance(value, dict): raise ValueError('Non-object tool result')
        if 'content' in value and (not isinstance(value['content'], list) or any(not isinstance(c, dict) for c in value['content'])): raise ValueError('Invalid tool content')
        if 'structuredContent' in value and not isinstance(value['structuredContent'], dict): raise ValueError('Non-object structured result')
        if value.get('isError'):
            message = '\n'.join(c.get('text', '') for c in value.get('content', []) if c.get('type') == 'text')
            if any(s in message.lower() for s in ('revision', 'stale', 'conflict', 'annotations changed', 'annotation changed', 'notebook changed', 'source changed', 'edited after this run', 'local file changed')):
                raise Failure('conflict', message, 4, 'Read fresh state and preserve newer edits. Use a new requestId only for a confirmed rejected write with changed arguments.')
            if any(s in message.lower() for s in ('may have completed', 'did not respond', 'disconnected')):
                raise Failure('outcome_unknown', message, 5, 'Inspect get_study_run and retry identical arguments and requestId.')
            raise Failure('tool_error', message)
        data = value.get('structuredContent', value)
        if name == 'status' and (not isinstance(data.get('browsers'), list) or any(not isinstance(b, dict) or not isinstance(b.get('browserId'), str) for b in data['browsers'])): raise ValueError('Invalid browser status')
        return data
    except (KeyError, StopIteration, ValueError, TypeError, AttributeError):
        raise Failure('invalid_response', 'Companion returned an invalid MCP response; mutation outcome may be unknown.', 5, 'Inspect the run receipt before retrying a mutation. Update companion and CLI together.')


def run(argv=None):
    parser = Parser(prog='study-keys', description=__doc__, epilog='All operations emit JSON {ok,data} or {ok:false,error:{code,message,hint}}. Exit: 0 success, 1 tool error, 2 usage, 3 companion, 4 conflict, 5 uncertain outcome. --skill/--help print text. Page targets are exact URLs, not the current tab.')
    parser.add_argument('--skill', action='store_true', help='Print the bundled Agent Skills Markdown; no setup/browser needed.')
    parser.add_argument('--launcher', type=Path, default=Path.home() / '.study-keys/.integration/launch-mcp', help='Explicit MCP launcher (default: ~/.study-keys/.integration/launch-mcp).')
    sub = parser.add_subparsers(dest='command')
    sub.add_parser('tools', help='List bundled MCP tools and exact input schemas; offline.')
    schema = sub.add_parser('schema', help='Show one bundled tool schema; offline.'); schema.add_argument('tool')
    status = sub.add_parser('status', help='Diagnose the companion and connected browsers.'); status.add_argument('--browser', help='Returned bridge ID; fail if absent.')
    for name, help_text in [('read', 'Read exact live page, existing notes and notebook.'), ('page', 'Read saved annotations and notebook through the browser.'), ('selection', 'Read selection on the exact page.'), ('notebook', 'Read the same editable notebook and revision.')]:
        command = sub.add_parser(name, help=help_text); command.add_argument('url'); command.add_argument('--browser', help='Returned browserId; never guess an ID.')
        if name == 'read':
            command.add_argument('--open', action='store_true', help='Allow opening the exact URL in an inactive tab if absent (default: require it already open).')
    call = sub.add_parser('call', help='Invoke a named MCP tool using its real schema.'); call.add_argument('tool'); call.add_argument('--browser')
    source = call.add_mutually_exclusive_group(required=True); source.add_argument('--json', help='One JSON object.'); source.add_argument('--file', help='UTF-8 JSON file, or - for stdin (max 650 KB).')
    call.add_argument('--image', type=Path, help='For render_notebook only: save PNG exclusively; existing files are never overwritten.')
    args = parser.parse_args(argv)
    if args.skill:
        print(skill_text(), end=''); return 0
    if not args.command:
        parser.print_help(); return 0
    tools = definitions()
    if args.command == 'tools':
        emit({'ok': True, 'data': {'tools': tools}}); return 0
    name = getattr(args, 'tool', None)
    definition = next((t for t in tools if t['name'] == name), None)
    if args.command in ('schema', 'call') and not definition:
        raise Failure('unknown_tool', 'Unknown tool: ' + name, 2, 'Run study-keys tools.')
    if args.command == 'schema':
        emit({'ok': True, 'data': definition}); return 0
    if args.command == 'call':
        try:
            if args.file:
                stream = sys.stdin if args.file == '-' else open(args.file, encoding='utf8')
                try: raw = stream.read(MAX_INPUT + 1)
                finally:
                    if stream is not sys.stdin: stream.close()
            else: raw = args.json
            if len(raw.encode('utf8')) > MAX_INPUT: raise ValueError('Request exceeds 650 KB; split drawing batches.')
            arguments = decode(raw)
            if not isinstance(arguments, dict): raise ValueError('Arguments must be one JSON object.')
        except (OSError, ValueError) as error:
            raise Failure('invalid_arguments', str(error), 2)
        if args.image and name != 'render_notebook': raise Failure('invalid_arguments', '--image requires render_notebook.', 2)
    else:
        name = {'read': 'read_page', 'page': 'get_page', 'selection': 'read_selection', 'notebook': 'get_notebook', 'status': 'status'}[args.command]
        definition = next(t for t in tools if t['name'] == name)
        arguments = {} if name == 'status' else {'url': args.url}
        if name == 'read_page': arguments['open'] = args.open
    if args.browser:
        if arguments.get('browserId') not in (None, args.browser): raise Failure('invalid_arguments', 'Conflicting browser IDs.', 2)
        arguments['browserId'] = args.browser
    try:
        from mcp_server import validate
        validate(arguments, definition['inputSchema'])
    except ValueError as error: raise Failure('invalid_arguments', str(error), 2)
    if getattr(args, 'image', None) and args.image.exists(): raise Failure('output_exists', 'Image already exists: ' + str(args.image), 2)
    data = invoke(args.launcher.expanduser().absolute(), name, arguments)
    if name == 'status':
        browsers = data.get('browsers', [])
        if args.browser and not any(b.get('browserId') == args.browser for b in browsers): raise Failure('browser_missing', 'Requested browser is not connected.', 3)
        data['connected'] = bool(browsers)
        if not browsers:
            raise Failure('browser_disconnected', 'Companion responds, but no Study Keys browser is connected.', 3, 'Keep Chrome running, check the extension companion connection, enable Allow connected local AI agents in setup, then reload the intended page.')
    if getattr(args, 'image', None):
        images = [c for c in data.get('content', []) if c.get('type') == 'image']
        if len(images) != 1 or images[0].get('mimeType') != 'image/png': raise Failure('invalid_image', 'Expected one PNG from render_notebook.')
        with args.image.open('xb') as output: output.write(base64.b64decode(images[0]['data'], validate=True))
        data = {'image': str(args.image.absolute()), 'content': [c for c in data['content'] if c.get('type') != 'image']}
    emit({'ok': True, 'data': data}); return 0


def main():
    try: return run()
    except Failure as error:
        emit({'ok': False, 'error': {'code': error.code, 'message': error.message, 'hint': error.hint}}); return error.status
    except (OSError, ValueError) as error:
        emit({'ok': False, 'error': {'code': 'local_error', 'message': str(error), 'hint': None}}); return 1


if __name__ == '__main__':
    sys.exit(main())
