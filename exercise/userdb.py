import dataclasses
import json

@dataclasses.dataclass
class User:
    id: int
    firstname: str
    lastname: str
    birth: str


def read_users_from_colon_separated_values(input):
    users = []
    for line in input:
        line = line.rstrip('\n')
        id, firstname, lastname, birth = line.split(':')
        users.append({
            'id': int(id),
            'firstname': firstname,
            'lastname': lastname,
            'birth': birth,
        })
    return users

def write_users_to_json(users, output):
    json.dump(users, output)

def read_userobjs_from_colon_separated_values(input):
    for line in input:
        line = line.rstrip('\n')
        id, firstname, lastname, birth = line.split(':')
        yield User(int(id), firstname, lastname, birth)

def write_userobjs_to_json(users, output):
    json.dump([dataclasses.asdict(user) for user in users], output)
