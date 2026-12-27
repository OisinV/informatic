import ast

st = "(91, 32, 'Hallo', 'Panzer')"
st = ast.literal_eval(st)

print(st)