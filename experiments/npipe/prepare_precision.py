"""Prepare the native PR4 inverse cache on a memory-limited Linux host."""
import argparse
import hashlib
from pathlib import Path
import resource

from getdist import IniFile
import numpy as np
from scipy.linalg.lapack import dgetrf, dgetri, dgetrs

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cache", type=Path, help="directory containing packages/ and the pinned Cobaya fixture")
root = parser.parse_args().cache / 'packages/data/planck_NPIPE_CamSpec/CamSpec_NPIPE'
headroom = int(next(line.split()[1] for line in Path('/proc/meminfo').read_text().splitlines()
                    if line.startswith('MemAvailable:'))) * 1024
cap = min(int(3.25 * 2**30), headroom-int(2.05*2**30))
assert cap >= 2.2*2**30, headroom
resource.setrlimit(resource.RLIMIT_AS, (cap,cap))
print('initial MemAvailable',headroom,'worker address space cap',cap,flush=True)
dataset = root/'CamSpec_NPIPE_12_6_cl.dataset'
params = IniFile(str(dataset))
params.params['use_cl'] = '143x143 217x217 143x217 TE EE'
key = hashlib.md5(str(params.params).encode('utf8')).hexdigest()
cache = root/f'{dataset.stem}_covinv_{key}.npy'
spectra = [line.split() for line in (root/params.params['data_ranges']).read_text().splitlines()
           if line.strip()]
keep = []
index = 0
for label, first, last in spectra:
    count = int(last)-int(first)+1
    if label in params.params['use_cl'].split():
        keep.extend(range(index,index+count))
    index += count
assert index == 11286 and len(keep) == 9915 and np.array_equal(keep,np.arange(1371,index))
n = len(keep)
raw = np.memmap(root/params.params['covmat_fiducial'], dtype=np.float32, mode='r',
                shape=(index,index))[1371:,1371:]
factor = np.empty((n,n), dtype=np.float64, order='F')
diagonal = np.sqrt(np.asarray(raw.diagonal(), dtype=np.float64))
max_antisym = 0.
max_scaled_antisym = 0.
for start in range(0,n,32):
    stop = min(start+32,n)
    slab = raw[start:stop]
    disparity = np.abs(slab.astype(np.float64)-raw[:,start:stop].T)
    max_antisym = max(max_antisym, disparity.max())
    max_scaled_antisym = max(max_scaled_antisym,
                             np.max(disparity / diagonal[start:stop,None] / diagonal[None,:]))
    factor[start:stop] = slab
print("max raw and scaled antisymmetry",max_antisym,max_scaled_antisym,flush=True)
# Preserve the distributed matrix including its small rounding asymmetry.
factor, permutation, status = dgetrf(factor, overwrite_a=True)
assert status == 0, status
rhs = np.random.default_rng(3948221).normal(size=(n,3))
reference, status = dgetrs(factor, permutation, rhs, overwrite_b=False)
assert status == 0, status
factor, status = dgetri(factor, permutation, lwork=64*n, overwrite_lu=True)
assert status == 0, status
np.testing.assert_allclose(factor @ rhs, reference, atol=2e-7, rtol=2e-8)
part = cache.with_suffix('.partial.npy')
out = np.lib.format.open_memmap(part,mode='w+',dtype=np.float32,shape=(n,n))
for start in range(0,n,32):
    stop = min(start+32,n)
    out[start:stop] = factor[start:stop]
out.flush()
applied = np.zeros_like(reference)
cov_applied = np.zeros_like(reference)
for start in range(0,n,32):
    stop = min(start+32,n)
    applied[start:stop] = out[start:stop] @ rhs
for start in range(0,n,32):
    stop = min(start+32,n)
    cov_applied[start:stop] = raw[start:stop] @ applied
print('RHS relative inverse errors', np.linalg.norm(applied-reference,axis=0)/np.linalg.norm(reference,axis=0))
print('C P32 b - b relative residuals',np.linalg.norm(cov_applied-rhs,axis=0)/np.linalg.norm(rhs,axis=0))
del out
part.replace(cache)
print('native cache',cache,cache.stat().st_size,flush=True)
