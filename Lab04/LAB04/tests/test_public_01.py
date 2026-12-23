import numpy as np,pandas as pd
D=pd.DataFrame(dict(Date=range(10),Revenue=range(10)))
M={k:pd.DataFrame({k:[1]}) for k in ['Product_Key','Store_Key','Date_Key']}
S=pd.DataFrame(dict(Sales_Line_ID=[1],Quantity=[1],Unit_Price=[21],Discount_Rate=[.5],**{k:[1] for k in M}))
F=pd.DataFrame(dict(Year=[2025]*3,Quarter=[1,1,2],Month=[1,2,4],Store=['A','B','A'],Revenue=[2,3,4]))
from src.exercise01 import *

def test_case_0():
    actual=assign_clusters([[1],[4]],[[0],[5]])
    expected=[0,1]
    assert np.allclose(actual,expected)

def test_case_1():
    actual=update_centroids(np.array([[0],[2]]),np.array([0,0]),np.array([[0],[9]]))
    expected=[[1],[9]]
    assert np.allclose(actual,expected)

def test_case_2():
    actual=compute_wcss(np.array([[1],[3]]),np.array([0,0]),np.array([[2]]))
    expected=2
    assert np.allclose(actual,expected)

def test_case_3():
    actual=sorted(kmeans_manual(np.array([[1,1],[1,2],[2,1],[8,8],[8,9],[9,8]]),np.array([[1,1],[8,8]]))[1].tolist())
    expected=[[4/3,4/3],[25/3,25/3]]
    assert np.allclose(actual,expected)
