from __future__ import absolute_import
from subprocess import Popen, PIPE
import sys 

def run(script, doc, output_file=None, options={}):
    """ process an Python script """

    if output_file:
        out = open(output_file, 'w')
    else:
        out = PIPE

    options = sum([['--'+key, value] for key,value in options.items()], [])

    proc = Popen([sys.executable, script] + options,
        stdin=PIPE, stdout=out, stderr=PIPE)

    doc_bytes = doc.encode('utf-8') if isinstance(doc, str) else doc
    stdout, stderr = proc.communicate(doc_bytes)
    if stderr:
        import planet
        planet.logger.error(stderr)

    return stdout.decode('utf-8') if isinstance(stdout, bytes) else stdout
