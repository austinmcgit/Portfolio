#TournamentScraper
#pd df implementation
#OOP implementation is also a possibility

from webbrowser import Chrome
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import DFtoDB as dfdb

class TournamentScraper():
    #create internet scraper

    def FetchHTML(self, driver, url):
        #retrieves and stores HTML
        driver.get(url)
        data = driver.find_element(By.ID, "grid")
        headers = data.find_elements(By.TAG_NAME, "th")
        rows = data.find_elements(By.TAG_NAME, "td")
        list_of_columns = [element.text for element in headers]

        return list_of_columns, rows

    def match(self, results, tournament, place):
        from numpy import add

        tournament.loc[(results[f'{place} Place Competitor'] == tournament['Name']) &
                        (results[f'{place} Place Team'] == tournament['Academy Name']) &
                        (results['Style'] == tournament['Style']), f'{place} Placements'] += 1
    
    def createSchoolDF(self, results, competitors):
        '''
        create a dictionary with kv pair of School Name and School pd df object.

        '''
        tournament = competitors
        tournament[['First Placements', 'Second Placements', 'Third Placements']] = 0
        placements = ['First', 'Second', 'Third']

        #Find rows where team == academy
        for place in placements:
            results.apply(self.match, args=[tournament, place], axis = 1)

        #Schools is dict of school name and dataframe
        #remove nan from unique_academies
        schools = {str(name).replace(' ', '_'):tournament.loc[tournament['Academy Name'] == name] 
                for name in tournament['Academy Name'].unique()}
        #applymap and pipe
        ''' 
        How to organize school df:
            School is meant to be a directory of students
            represent student names and attributes (placements, belts, etc)
            count placements from results

        extend placement columns to competitor df. 
        first place name and first place team assigned placement
        ...
        track full competitor df
        '''

        return tournament, schools

    '''
    Scrapes Competitor HTML. Stores attributes in list.
    Creates competitor df. List gets added to df.
    '''
    def createCompetitorDF(self, list_of_columns, rows):

        competitor = []
        columns = list_of_columns[1:-4]
        columns.extend(['Style', 'Age Group', 
                    'Age Division', 'Belt Division',
                    'Weight Division'])
        competitors = []
        for element in rows:
            '''
            bootstrap functions to reduce indentation
            '''
            print(element.text)
            # gi = competitors.filter(competitors['Style'] == 'GI')
            # nogi = competitors.filter(competitors['Style'] == 'NOGI')
            if any(style in element.text for style in ['GI ', 'NOGI ']):
                division = element.text.split(' - ')
                division[-1] = division[-1][:division[-1].find('(')-1] #remove weight
                competitor.extend(division)
            elif element.text == ' ' and len(competitor)==len(columns):
                competitor = competitor[:-3]
                competitors.append(competitor)
                competitor = []
            elif element.text != ' ' or (element.text == ' ' and 
                                        len(competitor)!=len(columns)):
                competitor.append(element.text)

        competitors = pd.DataFrame(competitors, columns=columns)        
        competitors.insert(0, 'Name', (competitors['First Name'] + ' ' 
                                + competitors['Last Name']))
        competitors.drop(columns=['Last Name', 'First Name'], inplace=True)
        print(competitors)
        return competitors

    '''
    One level of indentation: Less nested statements
    Guard Clauses
    less parameters is betters
    less coupling
        Files are building blocks like legos. Contain less functions
    Avoid hardcoding values
    Abstract names to increase reusability
    '''

    '''
    Combine webscraper funcs. Empty line is the flag for both functions.
    Rows are different.  
    '''
    def createResultsDF(self, list_of_columns, rows):
        '''
        Table columns are:
         Style, Age Group, Age Division, Belt Division, Weight Class, 
        First Place Competitor, First Place Team, 
        Second Place Competitor, Second Place Team, 
        Third Place Competitor, Third Place Team
        '''
        columns = ['Style', 'Age Group', 
                    'Age Division', 'Belt Division',
                    'Weight Division']
        columns.extend(list_of_columns[2:-1])
        results = []
        division = []

        '''
        append each attribute to list called division. Add list to table.
        Division is ordered the same as the columns
        HTML Elements have blank texts, skip those and append empty string 
            to meet requirements of pd df to match the len(list) to 
            len(results.columns)
        '''
        for element in rows[:100]: 
            if any(style in element.text for style in ['GI ', 'NOGI ']):
                if division:
                    division.extend([' '] * (11-len(division)))
                    results.append(division)
                    division = []
                division.extend(element.text.split(' - '))
            elif element.text == ' ':
                continue
            else:
                division.append(element.text)
        
        results = pd.DataFrame(results, columns=columns)
        return results
    
    def extract_df(self, file):
        return pd.read_excel(file)

if __name__ == "__main__":
    #Initially, web scraping had been used. This was meant to be a mental challenge.
    #The prod implementation would require highlighting the tables in the site
    #and pasting that into a csv sheet.


    competitor_file = 'Tournaments/Competitors/Pride41_competitors.csv'
    results_file = 'Tournaments/Results/Pride41_results.csv'
    # competitor_path = 'Tournaments/Competitors/'
    # results_path = 'Tournaments/Results/'
    # competitor_file = competitor_path+input('Please give competitor file name: ')
    # results_file = results_path+input('Please give results file name: ')
    competitors = pd.read_csv(competitor_file)
    results = pd.read_csv(results_file)

    #need to drop last 3 columns in competitors
    #split division columns
    #join first name + last name
    #
    print(competitors)
    print(results)
    # tournament_scraper = TournamentScraper()
    # schools = tournament_scraper.createSchoolDF(results=results,
    #                                     competitors=competitors)
    
    # school_db, school_cursor = dfdb.create_connection('Schools')

    # #append tournament results to db
    # for name, df in schools.items():
    #     dfdb.df_to_db(df, name, school_db, 'replace')
    #     frame = dfdb.db_to_df(name, school_db, school_cursor)
    #     print(frame)
    
    # dfdb.close_connection(school_db)

    '''
    driver = webdriver.Chrome(ChromeDriverManager().install())
    tournament_scraper = TournamentScraper()

    url = "https://t360reg.com/pride/results.aspx?tournamentid=5260"
    columns, rows = tournament_scraper.FetchHTML(driver, url)
    results = tournament_scraper.createResultsDF(
                                list_of_columns=columns, rows=rows)

    url = "https://t360reg.com/pride/registrantlist.aspx?tournamentid=5260"
    columns, rows = tournament_scraper.FetchHTML(driver, url)
    competitors = tournament_scraper.createCompetitorDF(
                            list_of_columns=columns, rows=rows)
    
    driver.close() 
    '''

    '''
    I can create a pd df with objects in columns
    '''



