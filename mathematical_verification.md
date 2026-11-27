# Mathematical verification

## Original system

\[
\begin{aligned}
x+y+z&=6\\
2x+y+3z&=13\\
x+2y+z&=8
\end{aligned}
\]

The augmented matrix is

\[
\begin{bmatrix}1&1&1&|&6\\2&1&3&|&13\\1&2&1&|&8\end{bmatrix}.
\]

## Row operations

1. \(R_2\leftarrow R_2-2R_1\):
   \((2,1,3\mid13)-2(1,1,1\mid6)=(0,-1,1\mid1)\).
2. \(R_3\leftarrow R_3-R_1\):
   \((1,2,1\mid8)-(1,1,1\mid6)=(0,1,0\mid2)\).

Result:
\[
\begin{bmatrix}1&1&1&|&6\\0&-1&1&|&1\\0&1&0&|&2\end{bmatrix}.
\]

3. \(R_3\leftarrow R_3+R_2\):
   \((0,1,0\mid2)+(0,-1,1\mid1)=(0,0,1\mid3)\).

Echelon form:
\[
\begin{bmatrix}1&1&1&|&6\\0&-1&1&|&1\\0&0&1&|&3\end{bmatrix}.
\]

The brief's proposed operation \(R_3\to -R_3\) is unnecessary. If performed, the row becomes \((0,0,-1\mid-3)\), not \((0,0,1\mid-3)\). The video uses the correct echelon form above.

## Back substitution

\[
z=3,\qquad -y+z=1\Rightarrow-y+3=1\Rightarrow y=2,
\]
\[
x+y+z=6\Rightarrow x+2+3=6\Rightarrow x=1.
\]

## Direct substitution check

\[
1+2+3=6,\qquad 2(1)+2+3(3)=13,\qquad 1+2(2)+3=8.
\]

Therefore \((x,y,z)=(1,2,3)\) satisfies all three original equations.
