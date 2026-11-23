"""s = 'a;b;;c'
sspl = s.split(';') # ['a', ';', 'b', ';', ';', 'c']
print(sspl)
print("".join(sspl))

a = ' x  y '
print(a.split()) #['', 'x','','','y']
print(a.split(' ')) #['x', 'y']

t = 'DEV_UKG.RAW.EMP'
print(t.rsplit('.', 1)) # ['DEV_UKG.RAW', 'EMP']

ad = 'host:5432:db'
print(ad.partition(':')) # ['host', '5432', 'db']

#print('-'.join(['2026', 11, '13'])) # type error, expected str but int appeared

c = ',a,'
print(c.split(',')) # ['a']

d = ' a '
print(d.split()) # [' ', 'a', ' ']

e = 'a=b=c'
print(e.partition('=')) # ['a', '=', 'b=c']

f = ',,'
print(f.split(',')) # ['','','']

g = '  hello world  '
print(g.split()) # ['hello', 'world']

h = 'a b'
print(h.split(' ')) # ['a','','b']

i = 'a=b=c'
print(i.rpartition('=')) # ('a=b', '=', 'c')

ast = '  a b  '
print(ast.strip()) # 'ab'

bst = '--id--'
print(bst.lstrip('-')) # 'id--'

cst = 'sales.csv'
print(cst.rstrip('.csv')) # 'sale'
print(cst.removesuffix('.csv')) # 'sales'

dst = 'DEV_QA_X'
print(dst.removeprefix('QA_')) # nothing, as DEV is in the prefix

ap = 'id'
print(ap.ljust(5)+'|') # '   id|'

print('7'.zfill(3)) # '007'
print('-7'.zfill(4)) # '-007'
print(ap.rjust(5, '0')) # 'id000'
print('abcdef'.center(4)) # no change

print('ab'.ljust(4, '.')) # 'ab..'
print('ab'.rjust(4, '.')) # '..ab'"""

# ---- Group 1: split / partition / join ----
print('a|b||c|'.split('|')) # 4 |s so we get 5 items - ['a', 'b','','c','']
print('  load   daily   claims '.split()) # ['load', 'daily', 'claims']
print('  load   daily   claims '.split(' ')) # ['','load','','','daily','','','claims','']
print('ODS_DEV.ANALYTICAL.FACT_CLAIMS'.rsplit('.', 1)) # ['ODS_DEV.ANALYTICAL', 'FACT_CLAIMS']
print('timeout=30=s'.partition('=')) # ['timeout', '30', 's']
print('no_equals_here'.partition('=')) # not found
print('\n'.join('row1\r\nrow2\r\n'.splitlines())) # a bit confusing

# ---- Group 2: strip / pad ----
print(repr('\t claims \n'.strip())) # ['claims']
print('report.parquet'.rstrip('.parquet')) # ['report', '']
print('report.parquet'.removesuffix('.parquet')) # 'report'
print('QA_ODS'.removeprefix('DEV_')) # not found
print(repr('7'.rjust(3, '0')), repr('-7'.rjust(3, '0')), repr('-7'.zfill(3))) # 700, -70, 0-7
print(repr('id'.ljust(5, '.')), repr('id'.center(6, '-'))) # id..., --id--

# ---- Group 3: search / test ----
p = 'raw/finance/2026/gl.csv'
print(p.find('/'), p.rfind('/'), p.find('x'), p.count('/')) # 3, 16, not found, 3
print(p.startswith(('raw/', 'bronze/')), p.endswith('.CSV')) # true, false
print('ababab'.count('aba')) # 1

# ---- Group 4: replace / translate / case ----
print('ababab'.replace('aba', 'X')) # xbab
print('a-b c/d'.translate(str.maketrans({'-': '_', ' ': '_', '/': None}))) # a_bcd
print('cat'.replace('c', 'ca').replace('a', 'o')) # coot
print('data insights'.title(), 'dATA iNSIGHTS'.capitalize(), 'Data'.swapcase()) # Data Insights, Data insights, dATA
print('  Active '.strip().casefold() == 'ACTIVE'.casefold()) # true

# ---- Group 5: is... checks ----
print('A12'.isalnum(), 'A12'.isupper(), '0042'.isdecimal(), '4.2'.isdecimal(), ''.isspace()) # true, true, false, true, false

# ---- Combined: clean a messy config line ----
raw = '  Dept: Mental Health / Outpatient  '
key, _, value = raw.strip().partition(':') # ['Dept', ' Mental Health / Outpatient']
print(repr(key), repr(value.strip())) # Dept, ' Mental Health / Outpatient'
print(value.strip().replace(' / ', '_').replace(' ', '_').upper()) # Mental Health _ Outpatient, MENTAL_HEALTH__OUTPATIENT
# Comment: why is partition safer than split(':') for this unpacking?
# Comment: why did value need its own .strip() after partition? because the value would still be having leading and trailing spaces after the partition 