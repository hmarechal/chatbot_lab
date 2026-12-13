"""Fast checks of learning goals, without model calls. Use --solution to check the answer."""
import argparse
import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('lab',type=int,choices=[3,4,5,8,9])
parser.add_argument('--solution',action='store_true')
a=parser.parse_args()
path=ROOT/f'lab_{a.lab}'/('solution/exercise.py' if a.solution else 'exercise.py')
spec=importlib.util.spec_from_file_location('exercise',path); module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
history=[[{'role':'user','content':str(i)},{'role':'assistant','content':str(i)}] for i in range(8)]
try:
    messages=module.build_messages('Be brief',history,'New question',False)
    assert messages==[{'role':'system','content':'Be brief'},{'role':'user','content':'New question'}], 'Include system + current user; no history when memory is off.'
    if a.lab>=4:
        remembered=module.build_messages('Be brief',history,'New question',True)
        assert remembered[1:-1]==[m for exchange in history[-6:] for m in exchange], 'Include the last six complete exchanges when memory is on.'
    if a.lab>=5:
        payload={};module.configure_thinking(payload,True,256)
        assert payload.get('chat_template_kwargs',{}).get('enable_thinking') is True, 'Enable thinking in chat_template_kwargs.'
        assert payload.get('reasoning_budget_tokens')==256, 'Forward the selected thinking budget.'
    if a.lab>=8:
        schema={'type':'function'};payload={};module.configure_tools(payload,False,schema)
        assert 'tools' not in payload, 'Do not declare disabled tools.'
        payload={};module.configure_tools(payload,True,schema)
        assert payload.get('tools')==[schema], 'Declare the enabled tool schema.'
        assert module.allowed_tool('generate_image',True), 'Allow the known enabled tool.'
        assert not module.allowed_tool('generate_image',False), 'Refuse the disabled tool.'
        assert not module.allowed_tool('run_command',True), 'Refuse unknown tools.'
except AssertionError as error:
    raise SystemExit('Not yet / Pas encore: '+str(error))
print('Python exercise OK / Exercice Python réussi.')
if a.lab==9:print('Also check the image display in the browser / Vérifier aussi l’affichage de l’image dans le navigateur.')
