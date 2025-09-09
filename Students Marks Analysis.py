#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#pip install numpy
#pip install pandas
#pip install matplotlib
#pip install seaborn


# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[3]:


df = pd.read_csv("Expanded_data_with_more_features.csv")
print(df.head())


# In[5]:


df.describe()


# In[6]:


df.info()


# In[7]:


df.isnull().sum()


# In[8]:


df = df.drop("Unnamed: 0", axis = 1)
print(df.head())


# # change weekly study hours coloumn

# In[12]:


df["WklyStudyHours"] = df["WklyStudyHours"].str.replace("05-10","05-10")
df.head()


# # gender distribution

# In[23]:


plt.figure(figsize= (5,5))
ax = sns.countplot(data = df, x = "Gender")
ax.bar_label(ax.containers[0])
plt.title("Gender distribution")
plt.show()


# # from the above chart we analysed that:
# #the number of females in the data is more than the number of males

# In[16]:


gb = df.groupby("ParentEduc").agg({"MathScore":'mean',"ReadingScore":"mean","WritingScore":"mean"})
print(gb)


# In[24]:


plt.figure(figsize= (4,5))
sns.heatmap(gb, annot = True)
plt.title("Relationship b/w Parent's Education and Student's Score")
plt.show()


# In[20]:


#from the above chart we have concluded that the education of the parents have a good scores 


# In[21]:


gb1 = df.groupby("ParentMaritalStatus").agg({"MathScore":'mean',"ReadingScore":"mean","WritingScore":"mean"})
print(gb1)


# In[25]:


plt.figure(figsize= (4,5))
sns.heatmap(gb1, annot = True)
plt.title("Relationship b/w Parent's Marital status and Student's Score")

plt.show()


# In[26]:


#from the above chart we have concluded that there is no/negligible impact on the
#student's score due to their parent's marital status


# In[27]:


sns.boxplot(data = df, x = "MathScore")
plt.show()


# In[28]:


sns.boxplot(data = df, x = "ReadingScore")
plt.show()


# In[29]:


sns.boxplot(data = df, x = "WritingScore")
plt.show()


# In[31]:


print(df["EthnicGroup"].unique())


# 

# In[ ]:





# In[ ]:




