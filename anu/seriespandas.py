import pandas as pd
s1 = pd.Series([1,2,3,4,5,6])
s2 = pd.Series({'name':'anu','age':'20','city':'vijayawada'})
df1 = pd.DataFrame({
    'name':['anu','pujitha', 'navya', 'puni', 'sweety', 'rushi'],

    'age':[20,19,22,25,26,19],

    'city':['vijayawada','hyderabad','banglore','kerala','mumbai','delhi'],
})
print(s1)
print(s2)
print(df1)