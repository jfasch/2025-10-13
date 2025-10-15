import userdb
import sys

input = open(sys.argv[1], encoding='cp1252')
output = open(sys.argv[2], 'w', encoding='ascii')

userdb.write_userobjs_to_json(
    userdb.read_userobjs_from_colon_separated_values(input), 
    output)
