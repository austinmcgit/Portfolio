#Tests
#Python 3.11
#a file for unit testing the DBBuild function

from DBBuild.Profiler import Profiler
from DBBuild.CodeProfiles import CodeProfiles

def test_function(arg):
    print('hello world')

def store_test(db, profile):
    db.store_profile(profile=profile)

def select_test(db, fields, table):
    print(db.execute(f'SELECT {fields} FROM {table}'))

def drop_test(db, table):
    db.drop(table)

def test(func=test_function, args=[None], table="test_function", fields="time, bytes"):
    profile = Profiler()
    db = CodeProfiles()

    profile.profile(func, args)

    #store_test(db, profile)
    #select_test(db, fields, table)
    #drop_test(db, 'test_function')


# Need to test destructor
