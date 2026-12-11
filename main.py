from unicodedata import numeric

notes = [
    {
        "id":1,
        "topic":"Variable",
        "tags":['python','basic'],
        "learned":True
    },
        {
        "id":2,
        "topic":"Loop",
        "tags":['python','basic'],
        "learned":False
    },
        {
        "id":3,
        "topic":"Condition",
        "tags":['easy','if-else'],
        "learned":True
    },
        {
        "id":4,
        "topic":"OOP",
        "tags":['Modern python','Advance'],
        "learned":False
    },
]


def find_note_with_tag(tag:str|None=None):
    for note in notes:
        if tag in note['tags']:
            print(note)
            break
    print("No note found with the given tag")


def find_note(notes:list,name:str):
    for note in notes:
        if note['topic']==name:
            print(note)
            break

find_note(notes,"OOP")
find_note(notes,"HH")