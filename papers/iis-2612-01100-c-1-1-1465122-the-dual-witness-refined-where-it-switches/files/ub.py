import numpy as np
def g_abs(x, tk, ck):
    """|g(x)| for psi = e^{pi t} c_k on [t_k, t_{k+1}), zero beyond t_K. tk: K+1 knots, ck: K values"""
    x = np.atleast_1d(x)[:, None]; a = np.pi - 2j*np.pi*x
    E = np.exp(a*tk[None, :])
    S = (ck[None, :]*(E[:, 1:]-E[:, :-1])).sum(1)
    return 2/np.abs(1-2j*x[:, 0])*np.abs(1-S)
if __name__ == '__main__':
    T = np.array([0, 0.1509068, 0.2090402, 0.2318820, 0.2409230, 0.2629189, 0.2789340, 0.2820042])
    c = np.array([1, -1, 1, -1, 1, -1, 1.0])
    x = np.linspace(0, 30, 300001); v = g_abs(x, T, c)
    print('g(0)=', v[0], 'max', v.max(), 'at', x[v.argmax()])
    for x0 in (0, 0.2902, 1.0410): 
        xx = np.linspace(x0-0.05, x0+0.05, 20001); print(x0, g_abs(xx, T, c).max())
