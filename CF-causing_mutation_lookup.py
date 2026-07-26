#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np


# In[4]:


df = pd.read_csv("CFTR2_30January2026.csv")
df


# In[46]:


def CF_interpretation(df, variant):
    df= df
    for i in range(df.shape[0]):
        for j in range(4):
            if df.iloc[i,j] == variant:
                return df.iloc[i,7]


    return "no mutation information found in available data"






# In[9]:


df.shape


# In[12]:


i=0
j=0
df.iloc[i,j]


# In[29]:


CF_interpretation(df,"1112delT")


# In[30]:


CF_interpretation(df,"F508del")


# In[45]:


CF_interpretation(df,"c.-8G>C")


# In[32]:


CF_interpretation(df,"125G/C")


# In[34]:


df.iloc[56,]


# In[48]:


CF_interpretation(df,"cjhlf")


# In[ ]:




