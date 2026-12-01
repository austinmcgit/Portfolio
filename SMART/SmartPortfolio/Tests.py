#Tests
#Python 3.11
#a file for unit testing the DBBuild function

from Profiler import Profiler
from CodeProfilesDAO import CodeProfilesDAO

def test_function(arg):
    print('hello world')

def store_test(db, profile):
    db.store_profile(profile=profile)

def select_test(db, fields, table):
    print(db.execute(f'SELECT {fields} FROM {table}'))

def drop_test(db, table):
    db.drop(table)

def test(func=test_function, args=[None], table="test_function", fields="*"):
    profile = Profiler()
    db = CodeProfilesDAO()

    print(profile.profile(func, args))
    #store_test(db, profile)
    
test()

    
    #select_test(db, fields, table)
    #drop_test(db, 'test_function')


# Need to test destructor
