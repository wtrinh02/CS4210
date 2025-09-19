#-------------------------------------------------------------------------
# AUTHOR: Wesley Trinh
# FILENAME: title of the source file
# SPECIFICATION: Creates a decision tree based off the contact_lenscsv
# FOR: CS 4210- Assignment #1
# TIME SPENT: how long it took you to complete the assignment
#-----------------------------------------------------------*/

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy OR pandas. You have to work here only with standard
# dictionaries, lists, and arrays

#importing some Python libraries
from sklearn import tree
import matplotlib.pyplot as plt
import csv
db = []
X = []
Y = []

#reading the data in a csv file
with open('contact_lens.csv', 'r') as csvfile:
  reader = csv.reader(csvfile)
  for i, row in enumerate(reader):
      if i > 0: #skipping the header
         db.append (row)

#encode the original categorical training features into numbers and add to the 4D array X.
#--> add your Python code here
# X =
Age = {"Young": 0, "Presbyopic": 1, "Prepresbyopic": 2}
Spectacle_Prescription = {"Myope": 0, "Hypermetrope": 1}
Astigmatism = {"Yes": 0, "No": 1}
Tear_Production_Rate = {"Reduced": 0, "Normal": 1}
Lenses = {"Yes": 0, "No": 1}

for row in db:
   data = [
      Age[row[0]], 
      Spectacle_Prescription[row[1]],
      Astigmatism[row[2]],
      Tear_Production_Rate[row[3]]
   ]
   X.append(data)
   Y.append(Lenses[row[4]])
#encode the original categorical training classes into numbers and add to the vector Y.
#--> addd your Python code here
# Y =



# Encode features into X and labels into Y


#fitting the decision tree to the data using entropy as your impurity measure
#--> addd your Python code here
clf = tree.DecisionTreeClassifier(criterion="entropy")
clf = clf.fit(X,Y)

#plotting the decision tree
tree.plot_tree(clf, feature_names=['Age', 'Spectacle', 'Astigmatism', 'Tear'], class_names=['Yes','No'], filled=True, rounded=True)
plt.show()