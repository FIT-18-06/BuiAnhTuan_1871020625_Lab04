import numpy as np,pandas as pd
D=pd.DataFrame(dict(Date=range(10),Revenue=range(10)))
M={k:pd.DataFrame({k:[1]}) for k in ['Product_Key','Store_Key','Date_Key']}
S=pd.DataFrame(dict(Sales_Line_ID=[1],Quantity=[1],Unit_Price=[21],Discount_Rate=[.5],**{k:[1] for k in M}))
F=pd.DataFrame(dict(Year=[2025]*3,Quarter=[1,1,2],Month=[1,2,4],Store=['A','B','A'],Revenue=[2,3,4]))
from src.exercise02 import *

def test_case_0():
    actual=fit_kmeans([[0],[1],[8],[9]],2).inertia_
    expected=1
    assert np.allclose(actual,expected)

def test_case_1():
    actual=evaluate_clusters([[0],[0],[5],[5]],[0,0,1,1])
    expected=1
    assert np.allclose(actual,expected)

def test_case_2():
    actual=summarize_clusters(pd.DataFrame(dict(M=[2,4])),[1,1]).values
    expected=[[3]]
    assert np.allclose(actual,expected)
