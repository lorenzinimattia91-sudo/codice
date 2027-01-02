"""Inquadratura: centro x della coppia (ogni 0,5 s) e riga alta y0, in pixel dell'originale 480x852"""
import numpy as np
CX=np.array([108,103,92,85,82,88,83,78,72,72,85,85,82,85,84,80,90,98,86,68,55,55,62,78,100,105,103,98,108,112,102,95,95,108,118,126,125,118,115,112,105,112,115,110,108,105,107,107,107])*2.626
Y0=([0,8,9.5,10,11.5,12.5,13,13.5,14,18,21,24],[0,10,15,25,35,95,105,75,60,50,15,10])
_k=np.exp(-np.linspace(-2,2,31)**2);_k/=_k.sum()
def _sm(a): return np.convolve(np.pad(a,15,'edge'),_k,'valid')
_t=np.arange(0,24.5,1/30)
CXS=_sm(np.interp(_t,np.arange(len(CX))*.5,CX)); Y0S=_sm(np.interp(_t,*Y0))
