import json
from main import run
from src.chat.answer import answer_question

a,b,changes,fa,fb=run('data/samples/export_gas_compressor.pdf','data/samples/lift_gas_compressor.pdf',False)
gt=json.load(open('eval/datasets/ground_truth.json'))
attr_hits=0
for k,vals in gt['expected_attributes'].items():
    attr_hits += int(fa.get(k)==vals[0]) + int(fb.get(k)==vals[1])
attr_total=2*len(gt['expected_attributes'])
qa_hits=0; citation_hits=0
for item in gt['qa']:
    ans=answer_question(item['question'],a,b,changes,fa,fb)
    qa_hits += int(all(v in ans for v in item['must_contain']))
    citation_hits += int(ans.count('[PID:') >= item['citation_count'])
print('\nEVALUATION SCORECARD')
print(f'Attribute extraction accuracy: {attr_hits/attr_total:.3f} ({attr_hits}/{attr_total})')
print(f'Chat answer correctness:      {qa_hits/len(gt["qa"]):.3f} ({qa_hits}/{len(gt["qa"])})')
print(f'Citation accuracy:            {citation_hits/len(gt["qa"]):.3f} ({citation_hits}/{len(gt["qa"])})')
print('Known failure: geometric symbol movement is not evaluated from vector primitives in this focused build.')

