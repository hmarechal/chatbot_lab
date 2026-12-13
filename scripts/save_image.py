"""Extract PNG bytes from a completed native FLUX job JSON response."""
import argparse
import base64
import json
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument('response', type=Path)
parser.add_argument('output', type=Path)
a = parser.parse_args()
job = json.loads(a.response.read_text(encoding='utf-8-sig'))
if job.get('status') != 'completed':
    parser.error('Job is not completed. Poll the job URL again. Status: ' + str(job.get('status')))
a.output.write_bytes(base64.b64decode(job['result']['images'][0]['b64_json'], validate=True))
print(a.output.resolve())
