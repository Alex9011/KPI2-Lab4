from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
source = (root / 'process.puml').read_text(encoding='utf-8')
lines = [line.strip() for line in source.splitlines() if line.strip()]
problems = []

if lines[0] != '@startuml' or lines[-1] != '@enduml':
    problems.append('The PlantUML document must have exactly one start and end marker')
if lines.count('@startuml') != 1 or lines.count('@enduml') != 1:
    problems.append('Only one diagram is allowed')
if lines.count('start') != 1 or lines.count('stop') != 6:
    problems.append('Expected one start, five rejection endings, and one success ending')
if len([line for line in lines if line.startswith('if (')]) != 5 or lines.count('endif') != 5:
    problems.append('The five business decisions must be balanced')
if lines.count('fork') != 1 or lines.count('fork again') != 1 or lines.count('end fork') != 1:
    problems.append('Expected one split into two parallel tasks and one join')
if len(set(re.findall(r'(?m)^\|([^|]+)\|$', source))) != 3:
    problems.append('Expected the librarian, library system, and database swimlanes')
if lines.count('<<sendSignal>>') != 7 or lines.count('<<acceptEvent>>') != 7:
    problems.append('Expected request, five rejections and success to have matched signals')
for i, line in enumerate(lines):
    if line in ('<<sendSignal>>', '<<acceptEvent>>') and (i == 0 or not lines[i-1].startswith(':')):
        problems.append('Signal stereotypes must directly follow an activity')
if 'Copy.available' in source:
    problems.append('Copy.available must not be introduced')
for term in ['UC-05', 'borrowedAt', 'dueAt > borrowedAt', 'returned_at = NULL', 'Створити нову Loan', 'Почати транзакцію', 'Заблокувати рядок Copy', 'Повторно перевірити відкриту Loan', 'Відкотити транзакцію', 'Зафіксувати транзакцію']:
    if term not in source:
        problems.append('Missing process element: ' + term)
if source.index('Зафіксувати транзакцію') > source.index('fork'):
    problems.append('The parallel part must start after the transaction commits')
if any(line.startswith("'") or line.startswith('//') for line in lines):
    problems.append('The PlantUML source contains comments')

svg = root / 'render/process.svg'
if not svg.is_file() or svg.stat().st_size < 1000:
    problems.append('SVG preview is missing')
else:
    try:
        tree = ET.parse(svg).getroot()
        if not tree.tag.endswith('svg'):
            problems.append('Invalid SVG root element')
    except ET.ParseError as err:
        problems.append('SVG XML error: ' + str(err))

for file in root.rglob('*.md'):
    text = file.read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)]+)\)', text):
        if target.startswith(('https:', 'http:', '#', 'mailto:')):
            continue
        if not (file.parent / target.split('#')[0]).exists():
            problems.append(f'Broken link in {file.relative_to(root)}: {target}')

if problems:
    print('FAIL')
    for problem in problems:
        print('-', problem)
    sys.exit(1)
print('PASS: one UC-05 activity, 5 decisions, 6 end paths, 3 swimlanes, 1 fork/join, 7 signal pairs, valid SVG XML and local links')
