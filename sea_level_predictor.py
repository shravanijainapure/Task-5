import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', alpha=0.5, label='Actual Data')

    # 3. Create first line of best fit (using all available data)
    # Get the slope and y-intercept
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    # Generate an array of years from 1880 through 2050 for the prediction line
    years_all = pd.Series([i for i in range(1880, 2051)])
    line_all = res_all.slope * years_all + res_all.intercept
    
    # Plot the first line of best fit
    plt.plot(years_all, line_all, color='red', label='Best Fit Line (1880-2014)')

    # 4. Create second line of best fit (using data from year 2000 onwards)
    # Filter dataset for year >= 2000
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    
    # Generate an array of years from 2000 through 2050 for the second prediction line
    years_recent = pd.Series([i for i in range(2000, 2051)])
    line_recent = res_recent.slope * years_recent + res_recent.intercept
    
    # Plot the second line of best fit
    plt.plot(years_recent, line_recent, color='green', label='Best Fit Line (2000-2014)')

    # 5. Add labels, title, and legend
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Adjust axis limits slightly so the data and prediction lines display cleanly
    plt.xlim(1870, 2060)

    # Save plot and return data for testing (don't change this part)
    plt.savefig('sea_level_plot.png')
    return plt.gca()