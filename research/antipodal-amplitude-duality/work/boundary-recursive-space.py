# /// script
# dependencies = ["python-flint"]
# ///
"""Intrinsic recursive necessary-symbol space over a prime field.

No published C-space basis, empirical pruning, or finite symbol fit is used.
"""
from collections import defaultdict
from pathlib import Path
import argparse
import json
import resource
import subprocess
import time
from flint import nmod_mat

HERE = Path(__file__).resolve().parent
BANNED = [(a,b) for a in range(6) for b in range(6)
          if (a >= 3 and b >= 3 and a != b) or abs(a-b)==3]
WEDGE = [
    {(0,1):1,(0,2):1,(1,0):-1,(2,0):-1},
    {(2,0):1,(2,1):1,(0,2):-1,(1,2):-1},
    {(3,1):1,(3,2):-1,(1,3):-1,(2,3):1,(4,2):1,(4,0):-1,
     (2,4):-1,(0,4):1,(5,0):1,(5,1):-1,(0,5):-1,(1,5):1,
     (2,1):4,(1,2):-4},
]
RELATIONS = [{pair:1} for pair in BANNED]+WEDGE
CORNER = ({0:1,1:-1},{0:-1,1:-1,2:-2},{0:-1,1:1},
          {0:-1,2:-1},{2:1},{1:-1,2:-1})
EDGE = ({0:1,1:-1,2:-1},{0:-1,1:-1,2:1},{0:-1,1:1,2:-1},
        {0:-1,1:1},{2:-1},{0:1,1:-1})
PERMS = ((1,2,0,4,5,3),(1,0,2,4,3,5))


def sparse_kernel(rows, columns, prime):
    rows=[{j:c%prime for j,c in r.items() if c%prime} for r in rows]
    rows=[r for r in rows if r]
    matrix=nmod_mat(len(rows),columns,prime)
    for i,row in enumerate(rows):
        for j,c in row.items(): matrix[i,j]=c
    reduced,rank=matrix.rref()
    pivots=[]
    for i in range(rank):
        pivots.append(next(j for j in range(columns) if reduced[i,j]))
    free=[j for j in range(columns) if j not in set(pivots)]
    basis=[]
    for j in free:
        row={j:1}
        for i,pivot in enumerate(pivots):
            c=(-int(reduced[i,j]))%prime
            if c: row[pivot]=c
        basis.append(row)
    return basis,free,rank,len(rows)


def clean(row,prime):
    return {k:c%prime for k,c in row.items() if c%prime}


def append_normal(old,letter_map,prime):
    result=defaultdict(int)
    for (logs,bits),c in old.items():
        for letter,value in letter_map.items():
            if letter==2: result[logs+1,bits]+=c*value
            elif logs==0: result[0,(bits<<1)|letter]+=c*value
    return clean(result,prime)


def normals(coaction,old,mapping,prime):
    candidates=[append_normal(row,mapping[a],prime) for row in old for a in range(6)]
    output=[]
    for basis in coaction:
        row=defaultdict(int)
        for j,c in basis.items():
            for key,value in candidates[j].items(): row[key]+=c*value
        output.append(clean(row,prime))
    return output


def constraints(previous,previous_dimension,corner,prime):
    rows=defaultdict(lambda:defaultdict(int))
    by_pair=defaultdict(list)
    for relation,terms in enumerate(RELATIONS):
        for pair,c in terms.items(): by_pair[pair].append((relation,c))
    for i,coaction in enumerate(previous):
        for position,value in coaction.items():
            prefix,b=divmod(position,6)
            for a in range(6):
                for relation,c in by_pair[b,a]: rows['local',prefix,relation][i*6+a]+=c*value
    for channel,normal in enumerate(corner):
        terminal=3+channel
        for i,tensor in enumerate(normal):
            for key,value in tensor.items(): rows['corner',channel,key][i*6+terminal]+=value
    return list(rows.values())


def actions(coaction,free,old_actions,prime):
    dimension=len(coaction); old_dimension=old_actions[0].nrows()
    output=[]
    for permutation,old in zip(PERMS,old_actions):
        new=nmod_mat(dimension,dimension,prime)
        for a in range(6):
            selected=[(j,position//6) for j,position in enumerate(free) if position%6==permutation[a]]
            if not selected: continue
            piece=nmod_mat(dimension,old_dimension,prime)
            for i,row in enumerate(coaction):
                for position,c in row.items():
                    if position%6==a: piece[i,position//6]=c
            product=piece*old
            for j,k in selected:
                for i in range(dimension): new[i,j]=product[i,k]
        output.append(new)
    return output


def final_invariants(coaction,action,prime):
    dimension=len(coaction); rows=defaultdict(dict)
    for i,row in enumerate(coaction):
        for position,c in row.items():
            if position%6<3: rows['final',position][i]=c
    for generator,matrix in enumerate(action):
        for j in range(dimension):
            row={i:(int(matrix[i,j])-int(i==j))%prime for i in range(dimension)}
            rows['group',generator,j]=row
    return sparse_kernel(list(rows.values()),dimension,prime)[0]


def restricted_rank(basis,images,prime):
    columns=[]
    for vector in basis:
        row=defaultdict(int)
        for i,c in vector.items():
            for key,value in images[i].items(): row[key]+=c*value
        columns.append(clean(row,prime))
    keys=sorted(set().union(*(row.keys() for row in columns))) if columns else []
    index={key:i for i,key in enumerate(keys)}
    matrix=nmod_mat(len(keys),len(columns),prime)
    for j,row in enumerate(columns):
        for key,c in row.items(): matrix[index[key],j]=c
    return matrix.rank(),len(keys)


def quota_remaining():
    monitor=Path('/tmp/antipodal-quota-monitor.py')
    if not monitor.exists(): return None
    try:
        text=subprocess.check_output(['uv','run',str(monitor)],text=True,timeout=10)
        return json.loads(text)['remaining_percent']
    except Exception: return None


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--weight',type=int,default=6)
    parser.add_argument('--prime',type=int,default=1000003)
    parser.add_argument('--seconds',type=int,default=180)
    args=parser.parse_args(); p=args.prime; start=time.monotonic()
    # Weight one consists of exactly a,b,c. Coaction is over the scalar unit.
    current=[{i:1} for i in range(3)]; previous_dimension=1
    maps=[]
    for channel in range(3):
        shift=(1-channel)%3
        permutation=tuple((j+shift)%3 for j in range(3))+tuple((j+shift)%3+3 for j in range(3))
        maps.append(tuple(CORNER[permutation[a]] for a in range(6)))
    maps.append(EDGE)
    normal=[[{(int(letter==2),int(letter==1)):value%p for letter,value in mapping[a].items()}
             for a in range(3)] for mapping in maps]
    action=[]
    for permutation in PERMS:
        matrix=nmod_mat(3,3,p)
        for i in range(3): matrix[i,permutation[i]]=1
        action.append(matrix)
    output={'prime':p,'construction':'Intrinsic complete recursive nullspace over F_p; no C-space input',
            'constraints':'first abc, recursive integrability, pair exclusions, and each new last-slot any-angle corner; S3 and final def imposed only for jet test',
            'normal_compression':'Coefficient of HPL word in R,B followed by E^k; all other E interleavings determined by integrability',
            'weight':{'1':{'dimension':3}},'stopped_reason':None}
    outpath=Path(__file__).with_suffix('.json')
    for weight in range(2,args.weight+1):
        remaining=quota_remaining()
        if remaining is not None and remaining<=2:
            output['stopped_reason']='quota at or below 2 percent'; break
        if time.monotonic()-start>args.seconds:
            output['stopped_reason']='elapsed-time bound'; break
        old_dimension=len(current)
        rows=constraints(current,previous_dimension,normal[:3],p)
        current,free,rank,rowcount=sparse_kernel(rows,old_dimension*6,p)
        new_action=actions(current,free,action,p)
        invariant=final_invariants(current,new_action,p)
        jet=[]
        for vector in current:
            row=defaultdict(int)
            for position,c in vector.items():
                i,last=divmod(position,6)
                if last in (4,5):
                    for key,value in normal[3][i].items(): row[last,key]+=c*value
            jet.append(clean(row,p))
        jrank,jrows=restricted_rank(invariant,jet,p)
        new_normal=[normals(current,old,mapping,p) for old,mapping in zip(normal,maps)]
        lrank,lrows=restricted_rank(invariant,new_normal[3],p)
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024**2
        record={'ansatz_dimension':old_dimension*6,'constraint_rows':rowcount,
                'constraint_rank':rank,'dimension':len(current),
                'S3_final_def_dimension':len(invariant),'maximal_first_jet_rank':jrank,
                'maximal_first_jet_kernel':len(invariant)-jrank,'leading_rank':lrank,
                'jet_rows':jrows,'elapsed_seconds':round(time.monotonic()-start,2),
                'maximum_rss_MiB':round(rss,1),'quota_remaining_before_weight':remaining,
                'free_coordinate':free}
        output['weight'][str(weight)]=record
        outpath.write_text(json.dumps(output,indent=2)+'\n')
        print({k:v for k,v in record.items() if k!='free_coordinate'},flush=True)
        previous_dimension=old_dimension; action=new_action; normal=new_normal
        if rss>2800:
            output['stopped_reason']='memory bound'; break
    outpath.write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__': main()
