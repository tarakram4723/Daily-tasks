'''
Start
  |
  v
Input: Sample1, Sample2
  |
  v
Calculate Mean of Sample1 (mean1) and Sample2 (mean2)
  |
  v
Calculate Variance of Sample1 (var1) and Sample2 (var2)
  |
  v
Compute Pooled Standard Deviation (pooled_std)
  |
  v
Calculate t-statistic:
  t = (mean1 - mean2) / (pooled_std * sqrt(1/len(sample1) + 1/len(sample2)))
  |
  v
Output: t-statistic value
  |
  v
End

pooled std dewviation is calculated by getting sqr root of pooled variable
1 x,y
2 find mean of sample1 and sample2
3 cal variance of sam1 and sam2
   variance of samp = sum(x)-mean(sam1)**2 for each value in the sample)/(no.of samples -1)
4 pooled variable = (lensamp1) - 1 * (variance of sample 1)+ (len samp2) - 1 * (variance of sample 2)/9len of sam 1 = len of sam2)-2
pooled std. devision = sgr root of pooled variable
5 to cal t static =(mean1-mean2)/(pooled std. devision ) sqr(1/len(samp1)=1/len(sam2))
'''
import math 

def t_stats(x, y):
    a = len(x)
    b = len(y)
    
    # Means
    mean1 = sum(x) / a
    mean2 = sum(y) / b
    
    # Variances
    var_x = sum((i - mean1) ** 2 for i in x) / (a - 1)
    var_y = sum((i - mean2) ** 2 for i in y) / (b - 1)
    
    # Pooled variance
    pooled_variance = (((a - 1) * var_x) + ((b - 1) * var_y)) / ((a + b) - 2)
    
    # Pooled standard deviation
    pooled_std = math.sqrt(pooled_variance)
    
    # T-statistic
    t_statistic = (mean1 - mean2) / (pooled_std * math.sqrt(1 / a + 1 / b))
    
    return t_statistic

x = [1, 2, 3, 4]
y = [4, 5, 6, 7]

t_stat = t_stats(x, y)
print('t_statistic:', t_stat)


    
