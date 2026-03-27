#Standard Deviation (σ) measures how much a given data set varies (called dispersion) between values in a set of data. Lower σ indicates the data points are closer to the mean (most often in our case, could be a separate expected value) indicated as μ.
# First Step is to calculate μ (expected value). Currently, this is the mean.
books = [2,4,4,4,5,5,7,9]
mean = sum(books)/len(books)
#Note to self, Python does not have a built-in average function, this is the correct way to write an average.
#Layman's terms, add all values together and devide by the number of values.

#Second Step: Square each value's deviation from μ (mean)
#We're squaring it to avoid negation issues with mismatches of positive and negative deviations
#Bit messy, essentially combining steps 2 and 3 to mean "Find the mean of the squared individual deviations"
deviations = []
for i in books:
    deviations.append((i-mean)**2)
    print(deviations)
    #Third Step: Find the mean of the deviations
    davg = sum(deviations)/len(deviations)
print(davg)
#Fourth Step: Find the square root of the deviation mean. This is your Standard Diviation (σ)
#This step is to account for the squaring we did earlier.
StandDev = davg**.5
print(StandDev)

#Let's combine everything into one function and test it with different data.
def StandardDeviation(list):
    avg = sum(list)/len(list)
    dev = []
    for i in list:
        dev.append((i-avg)**2)
        SD = ((sum(dev)/len(dev))**.5)
    return print(SD)

#Testing that the function returns the same value
StandardDeviation(books)

data = [3,2,4,6,8,9,3,7,9,0]
StandardDeviation(data)
