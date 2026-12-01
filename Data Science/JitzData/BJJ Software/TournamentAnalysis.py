import pandas as pd
import DFtoDB as dfdb
import TournamentScraper

def replace_division(df, columns):
    division = list(df['Division'].str.split(' - '))
    division = pd.DataFrame(division, columns=columns)  
    #remove weight
    division.iloc[:, division.shape[1]-1] = division.iloc[:, division.shape[1]-1].apply(lambda x: x.split('(')[0])
    df.drop(columns=['Division'], inplace=True)
    df = division.join(df)

    return df

def modify_competitors(competitors, columns=[]):
    competitors.drop(columns=competitors.columns[-3:], inplace=True)
    competitors['Last Name'] = competitors['First Name'] + ' ' + competitors['Last Name']
    competitors.rename(columns={'Last Name':'Name'}, inplace=True)
    competitors = replace_division(competitors, columns)
    competitors.drop(columns=['First Name'], inplace=True) 

    return competitors

def match(results, tournament, place):
        tournament.loc[(results[f'{place} Place Competitor'] == tournament['Name']) &
                        (results[f'{place} Place Team'] == tournament['Academy Name']) &
                        (results['Style'] == tournament['Style']), f'{place} Placements'] += 1

def createSchoolDF(results, competitors):
    '''
    School is meant to be a directory of students
    represent student names and attributes (placements, belts, etc)
    count placements from results
    '''
    tournament = competitors
    tournament[['First Placements', 'Second Placements', 'Third Placements']] = 0
    placements = ['First', 'Second', 'Third']

    #Find rows where team == academy
    for place in placements:
        results.apply(match, args=[tournament, place], axis = 1)

    #Create a dictionary with kv pair of School Name and School pd df object.
    #Schools is dict of school name and dataframe
    schools = {(str(name).replace(' ', '_')):
               tournament.loc[tournament['Academy Name'] == name] 
            for name in tournament['Academy Name'].unique()}
    #applymap and pipe

    return tournament, schools

def get_files():
    competitor_file = 'Tournaments/Competitors/Pride41_competitors.csv'
    results_file = 'Tournaments/Results/Pride41_results.csv'
    # competitor_path = 'Tournaments/Competitors/'
    # results_path = 'Tournaments/Results/'
    # competitor_file = competitor_path+input('Please give competitor file name: ')
    # results_file = results_path+input('Please give results file name: ')
    
    return competitor_file, results_file

def create_dataframes():
    competitor_file, results_file = get_files()
    competitors = pd.read_csv(competitor_file)
    results = pd.read_csv(results_file)
    columns = ['Style', 'Age Group', 
                'Age Division', 'Belt Division',
                'Weight Division']
    
    competitors = modify_competitors(competitors, columns)
    results = replace_division(results, columns)

    tournament_scraper = TournamentScraper.TournamentScraper()
    tournament, schools = tournament_scraper.createSchoolDF(results=results,
                                        competitors=competitors)
    
    return tournament, schools

def create_pivot_table(tournament):
    import numpy as np
    # import fastparquet
    # pivot.to_parquet('pride_41_pivot_table.parquet.qzip',
    #                     compression='gzip',
    #                     engine='fastparquet')

    pivot = pd.pivot_table(data=tournament, 
                            values='First Placements', 
                            columns=['Belt Division', 'Age Division', 'Weight Division'], 
                            index=['Academy Name', 'Style'], 
                            aggfunc=np.sum,
                            fill_value=0)
    pivot.to_csv('pride_41_pivot_table.csv')

def count_wins(school, filter=[]):
    # count the school wins in divisions by filters
    return school.loc[filter, school.columns[-3:]].sum()

def rate_school(school):
    placements = ['First', 'Second', 'Third']
    # calculate rates by summing points for each placement
    # then divide each placement by total competitors
    # calculate rank by summing rates for placements
    points_per_entry = []
    for place in placements:
        points_per_entry.append(school[f'{place} Placements'].sum())
    
    factors = [5,2,1]
    for i in range(len(points_per_entry)):
        points_per_entry[i] *= factors[i]
        points_per_entry[i] /= len(school)

    return sum(points_per_entry)

def analyze(schools):
    #wins, tournament rating, count of competitors and divisions
    for name, school in schools.items():
        get_statistics(school)
    # print(f'{name} has ' + str(len(school['Name'].unique())) + ' Competitors')

def get_statistics(school):
    # wins, tournament rating, count of competitors and divisions
    # count_wins(school, school['Belt Division'] == 'Blue Belt')
    wins = school.iloc[:, -3:].sum(axis=1).sum()
    rating = rate_school(school)
    size_of_school = len(school['Name'].unique())
    divisions = school.columns[:-4]
    number_of_divisions = [len(school[col].unique()) for col in divisions]
    
    #store statistics
    stats = [wins, rating, size_of_school]
    stats.extend(number_of_divisions)
    cols = ['wins', 'rating', 'size of school']
    cols.extend([f'number of {division}s' for division in divisions])
    statistics = {col:value for col, value in zip(cols, stats)}

    return statistics

def run_database_ops(schools):
    # use Pivot Table to display wins
    # print(*sorted(scores.items(), key=lambda x:x[1]), sep='\n')
    school_db, school_cursor = dfdb.create_connection('Schools')

    #append tournament results to db
    for name, df in schools.items():
        name = name.replace('-', '_').replace('&', '_').replace('/', 'n').replace('10', 'Tenth')
        dfdb.df_to_db(df, name, school_db, 'replace')
        # frame = dfdb.db_to_df(name, school_db, school_cursor)
    
    dfdb.close_connection(school_db)

if __name__ == "__main__":
    #Initially, web scraping had been used. This was meant to be a mental challenge.
    #The prod implementation would require highlighting the tables in the site
    #and pasting that into a csv sheet.
    tournament, schools = create_dataframes()
    create_pivot_table(tournament)
    analyze(schools)
    run_database_ops(schools)

