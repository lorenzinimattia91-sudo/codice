import torch,numpy as np,openvino as ov
from openvino import opset13 as op
def build(k,h,w):
    d=torch.load({'gen':'dl/realesr-general-x4v3.pth','ani':'dl/realesr-animevideov3.pth'}[k],map_location='cpu',weights_only=True)
    d=d.get('params',d.get('params_ema',d));d={a:b.float().numpy() for a,b in d.items()}
    x=op.parameter([1,3,h,w],np.float32);o=x;n=max(int(a.split('.')[1]) for a in d)
    for i in range(n+1):
        W=d[f'body.{i}.weight']
        if W.ndim==4:
            o=op.add(op.convolution(o,op.constant(W),[1,1],[1,1],[1,1],[1,1]),op.constant(d[f'body.{i}.bias'].reshape(1,-1,1,1)))
        else:o=op.prelu(o,op.constant(W.reshape(-1)))
    o=op.depth_to_space(o,'depth_first',4)
    t=op.concat([x]*16,1)  # nearest x4
    t=op.reshape(op.transpose(op.reshape(t,op.constant([1,16,3,h,w]),False),op.constant([0,2,1,3,4])),op.constant([1,48,h,w]),False)
    o=op.add(o,op.depth_to_space(t,'depth_first',4))
    return ov.Model([op.clamp(o,0.,1.)],[x])
