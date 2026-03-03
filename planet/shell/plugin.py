from __future__ import absolute_import
import os, sys, runpy
from io import StringIO

def run(script, doc, output_file=None, options={}):
    """ process an Python script using imp """
    save_sys = (sys.stdin, sys.stdout, sys.stderr, sys.argv)
    plugin_stdout = StringIO()
    plugin_stderr = StringIO()

    try:
        # redirect stdin
        sys.stdin = StringIO(doc)

        # redirect stdout
        if output_file:
            sys.stdout = open(output_file, 'w')
        else:
            sys.stdout = plugin_stdout

        # redirect stderr
        sys.stderr = plugin_stderr

        # determine __file__ value
        if "__file__" in options:
            plugin_file = options["__file__"]
            del options["__file__"]
        else:
            plugin_file = script

        # set sys.argv
        options = sum([['--'+key, value] for key,value in options.items()], [])
        sys.argv = [plugin_file] + options

        # run script
        cwd = os.getcwd()
        try:
            try:
                runpy.run_path(script, run_name='__main__')
            except SystemExit as e:
                if e.code:
                    import planet
                    planet.logger.error('%s exit rc=%d', plugin_file, e.code)
            except Exception as e:
                import traceback
                type, value, tb = sys.exc_info()
                plugin_stderr.write(''.join(
                   traceback.format_exception_only(type,value) +
                   traceback.format_tb(tb)))
        finally:
            if cwd != os.getcwd(): os.chdir(cwd)

    finally:
        # restore system state
        sys.stdin, sys.stdout, sys.stderr, sys.argv = save_sys

    # log anything sent to stderr
    if plugin_stderr.getvalue():
        import planet
        planet.logger.error(plugin_stderr.getvalue())

    # return stdout
    return plugin_stdout.getvalue()
