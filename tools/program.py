from inspect_ui import *
from struct import unpack_from
refs=[unpack_from('<I',d,i)[0]-0x8c010000 for i in range(0x640fc,0x6431c,4)]
ids=sorted(set(refs)-{0x54a10})
directions=['forward','right','back','left']
rows=[]
for side in directions:
    rows.extend(f'Move {side} {v} m.' for v in ['0.5','1','1.5','2','3'])
    rows.append(f'Move {side} until a move or stop command.')
rows.extend(f'Turn {side} {v} degrees.' for side in ['right','left'] for v in [15,30,45,60,90,180])
for jump in ['Jump high','Hop']:
    rows.extend(f'{jump} {side}.' for side in directions+['in place'])
    if jump=='Jump high':rows.append('Stop.')
rows+=['Accelerate if moving.','Brake hard.','Cancel the jump and descend.',
'Fire main weapon 10 degrees left.','Fire main weapon 5 degrees left.',
'Fire ahead or at the marked target with main weapon.',
'Fire main weapon 5 degrees right.','Fire main weapon 10 degrees right.',
'Fire the sub weapon.','Use the special weapon.']
for side in ['ahead','right','behind','left']:
    for r in ['short','medium','long']:
        rows.append('Scan ahead at medium range and mark enemies in range.' if (side,r)==('ahead','medium') else f'Scan {side} at {r} range.')
rows+=['Branch if radar detects '+s+'.' for s in ['an enemy','nothing','an obstacle','a boundary wall','a bullet or missile']]
rows+=['Branch if your unit is acting.']+[f'1 in {n} chance to branch.' for n in range(2,7)]
rows+=['Branch if the marked enemy is acting.']
rows+=[f'Branch if {s} is at {v}% or less.' for s in ['battery','damage tolerance'] for v in [5,30,50]]
rows+=[f'Branch if {s} is {h}.' for s in ['enemy','your unit'] for h in ['grounded','at mid-height','high up']]
rows+=['Branch when the CPU timer expires.','Branch if you marked an enemy.','Branch if an enemy marked you.','Branch if main ammo is empty.','Branch if out of special weapons.',
'Jump to Start.']+[f'Jump to label {v}.' for v in range(1,6)]
rows+=['Set Start. Your program begins here.']+[f'Set label {v}.' for v in range(1,6)]
rows+=['Do nothing. Use to connect chips.','Edit a program in another memory module.',
'Select a group of chips to move or copy.','Undo your program edits.',
'Trace the program flow.','Automatically remove faulty program sections.',
'Test your program on a moving Marionette.','Save the program and return to MARCS.',
'Hide the program trace.','Choose where to start selecting.','Paste the buffer contents.',
'Choose the memory module to edit.','Choose the simulation stage and enemy behavior.',
'Choose a basic movement chip for walking or jumping.',
'Choose an accelerator chip for actions like boosting.',
'Choose an attack chip.','Choose a radar chip to scan your surroundings.',
'Choose a chip to check radar results or unit status.',
'Choose a program flow control chip.','Choose where to end the selection.',
'Move selected chips to the buffer.','Copy selected chips to the buffer.',
'Delete selected chips.','Choose where to paste the buffer contents.']
assert len(ids)==len(rows),(len(ids),len(rows))
if __name__=='__main__':
    result={f'{i:x}':s for i,s in zip(ids,rows)}
    print(len(result),list(result.items())[47:53],list(result.items())[-3:])
    if '--write' in sys.argv:Path('work/translation/en/program.en.json').write_text(json.dumps(result,indent=2))
