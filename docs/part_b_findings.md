# Part B findings

**(a)** North Indian ranks first by total orders (97609), while Biryani ranks first by mean orders per restaurant (590.3534). The rankings differ because total orders = restaurants x mean orders: North Indian has 192 restaurants at a mean of 508.3802, while Biryani has 116 restaurants.

**(b)** Mid leads on mean orders (Budget 361.4941, Mid 433.1409, Premium 325.3695, Luxe 172.4222). The best cuisine and price cell is Biryani | Mid at 627.2469 orders per restaurant, among 26 cells with at least 10 restaurants.

**(c)** Test 1. H0: mean orders of Premium restaurants are at least those of Mid-tier restaurants. H1: Premium restaurants receive fewer orders on average than Mid-tier ones. Premium mean 325.3695, Mid mean 433.1409, one-tailed p = 0.0000 (below 0.00005, so it prints as 0.0000). At alpha 0.05 we reject H0. A Type I error would mean concluding that Premium restaurants get fewer orders when they do not, and cutting Premium catalog effort for no reason.

**(d)** Test 2 (Pizza mean 332.1134, Mughlai mean 332.2267, one-tailed p = 0.4979): we fail to reject H0 at alpha 0.05. Failing to reject H0 does not prove that Pizza does at least as well as Mughlai, or that the two are equal. It only says this sample does not give enough evidence of a gap, and a small sample or high spread can hide a real one. A Type II error here would mean missing a real order gap between Pizza and Mughlai, and so treating the two cuisines as equally attractive for catalog investment.

**(e)** Chain membership is a lurking variable: chain restaurants may be both priced higher and better known, so the price-tier pattern can appear without price causing it. The data shows correlation, not causation; cause unknown.
