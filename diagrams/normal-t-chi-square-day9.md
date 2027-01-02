# Day 9 diagrams — normal, t, chi-square and conditional PDF

## 1. Normal standardisation

```mermaid
flowchart TD
 A["X ~ N(μ, σ²)"] --> B["Subtract μ"]
 B --> C["Divide by σ, not σ²"]
 C --> D["Z = (X − μ)/σ ~ N(0,1)"]
 D --> E["Convert interval endpoints"]
 E --> F["Use Φ(b*) − Φ(a*)"]
```

**Text fallback:** start with a normal variable, subtract its mean and divide by its standard deviation. Convert both interval endpoints using the same transformation, then subtract the lower CDF from the upper CDF. For upper tails, use 1−Φ(z) or Φ(−z).

## 2. How t and chi-square are constructed

```mermaid
flowchart TD
 A["Independent Z₁,…,Zν ~ N(0,1)"] --> B["Square and sum"]
 B --> C["U = Σ Zᵢ² ~ χ²ν"]
 D["Independent Z ~ N(0,1)"] --> E["T = Z / √(U/ν)"]
 C --> E
 E --> F["Student t with ν degrees of freedom"]
 B --> G["Degrees of freedom = number of independent squared normals"]
```

**Text fallback:** a chi-square variable is a sum of independent squared standard normals. A Student t variable divides an independent standard normal by the square root of an independent chi-square variable divided by its degrees of freedom. The degrees of freedom are not interchangeable with sample size without checking which quantity is being estimated.

## 3. Conditional PDF integration

```mermaid
flowchart TD
 A["Identify joint support of (X,Y)"] --> B["Write fX,Y(x,y)"]
 B --> C["Fix y and determine all allowed x"]
 C --> D["Integrate joint density over x"]
 D --> E["Obtain marginal fY(y)"]
 E --> F["Check non-negativity and total integral = 1"]
```

**Text fallback:** sketch the joint support first. For each fixed y, determine the interval of x values allowed by that support. Integrate the joint density over exactly that interval to obtain the marginal density, then verify that the marginal integrates to one.

## GATE checks

- Standardise with σ.
- One squared standard normal contributes one chi-square degree of freedom.
- A sample residual sum after estimating one mean has n−1 degrees of freedom.
- For a conditional PDF, the support bounds may depend on the conditioned value.
