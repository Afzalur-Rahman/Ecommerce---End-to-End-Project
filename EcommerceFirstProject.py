#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd


# In[3]:


df = pd.read_excel('Ecommerce_Unclean_Project.xlsx')


# In[4]:


df.head()


# In[5]:


df.info()


# In[6]:


df.describe()


# In[8]:


df.shape


# In[10]:


df.isnull().sum()


# In[11]:


df.duplicated().sum()


# In[12]:


df.drop_duplicates(inplace=True)


# In[14]:


df.duplicated().sum()


# In[15]:


df.replace(['N/A','NULL',''],np.nan,inplace=True)


# In[16]:


#removes extra spaces 21.15

df = df.apply(lambda x: x.str.strip() if x.dtype == 'object' else x) 


# In[17]:


df['Customer_Name']= df['Customer_Name'].str.title()
df['City']= df['City'].str.title()
df['State']= df['State'].str.title()


# In[18]:


df = df[df['Email'].str.contains('@',na=False)]


# In[19]:


df['Order_Date']= pd.to_datetime(df['Order_Date'],errors = 'coerce')
df['Delivery_Date']= pd.to_datetime(df['Delivery_Date'],errors = 'coerce')


# In[20]:


cols = ['Qty','Unit_Price','Discount']

for c in cols:
       df[c] = pd.to_numeric(df[c],errors='coerce')


# In[21]:


df = df[df['Qty']>0]


# In[23]:


df['Discount'] = df['Discount'].fillna(0)

df['Phone']= df['Phone'].fillna('Unknown')
df['Delivery_Date'] = df['Delivery_Date'].fillna(df['Order_Date'])




# In[24]:


#feature engineering

df['Sales'] = df['Qty']*df['Unit_Price']


# In[25]:


df


# In[26]:


df['Net_Amount']= df['Sales']-(df['Sales']*df['Discount']/100)


# In[27]:


df


# In[28]:


df['Profit'] = df['Net_Amount']*0.20


# In[29]:


df


# In[30]:


df['Month']= df['Order_Date'].dt.month_name()


# In[31]:


df


# In[32]:


df['Year']= df['Order_Date'].dt.year


# In[33]:


df


# In[34]:


df['Weekday']= df['Order_Date'].dt.day_name()


# In[35]:


df


# In[36]:


df.info()


# In[40]:


df.isnull


# In[41]:


df.describe()


# In[42]:


df.to_csv('Clean_Ecommerce.csv',index=  False)


# In[43]:


#send data to mysql


# In[53]:


from sqlalchemy import create_engine

engine = create_engine('mysql+pymysql://root:1234@localhost:3306/ecommerce')


# In[55]:


df.to_sql(
       name='orders',
       con=engine,
       if_exists = 'replace',
    index=False

)


# In[56]:


df.shape


# In[ ]:




