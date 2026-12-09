
# What I was given
When I ran the tests , I noticed 3 issues, judging on their names it was easy to understand where and what the fix needed to be
- Issue 1:  test_city_aliases_ignore_case -->  the city names were being treated differently based on their case 
- Issue 2:  test_min_years_takes_the_lowest_number --> From the input the latter number was being taken not the lower end
- Issue 3: test_dedupe_ignores_case_and_tracking_params --> name didn't give me clear idea but reading the code I relaized that the duplicates were not being handled properly

# What I saw
When I started to read the code (feed.py) it was easy to pinpoint the issues (given the function names matched the test cases too)
- Function 1:  normalize_city(city) --> the CITY_ALIASES used lower case matching on both sides, but in the function we did not ensure the city being passed was in lower case
- Function 2: min_years(experience) --> nums[-1] was just returning the last number in the input i.e the upper limit
- Function 3: dedupe(jobs) --> The values of the dictionary were not being normalized before being checked for depulicates (i.e different cased words was not converted)

# What I conquered
For all issues I added simple fixes that doesnt affect the code on larger point
- For issue 1: added lower() method
- For issue 2: Used min() method to get the lower value
- For issue 3: Again used lower() as well as strip() metods to normalize the entries so that depulicates will be removed more efficiently
