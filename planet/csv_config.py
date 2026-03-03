from __future__ import absolute_import
from configparser import ConfigParser
import csv, io

# input = csv, output = ConfigParser
def csv2config(input, config=None):

    if not hasattr(input, 'read'):
        input = io.StringIO(input if isinstance(input, str) else input.decode('utf-8', 'replace'))
    elif isinstance(input.read(0), bytes):
        input.seek(0)
        input = io.TextIOWrapper(input, encoding='utf-8', errors='replace')

    if not config:
        config = ConfigParser()

    reader = csv.DictReader(input)
    for row in reader:
        section = row[reader.fieldnames[0]]
        if not config.has_section(section):
            config.add_section(section)
        for name, value in row.items():
            if value and name != reader.fieldnames[0]:
                config.set(section, name, value) 

    return config

if __name__ == "__main__":
    # small main program which converts CSV into config.ini format
    import sys, urllib.request, urllib.parse, urllib.error
    config = ConfigParser()
    for input in sys.argv[1:]:
        csv2config(urllib.request.urlopen(input), config)
    config.write(sys.stdout)
