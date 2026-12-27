# Melbourne's hidden valley, in Power BI

One table, `data/bourke-street-heights.csv`: a row every 20 m along Bourke Street, with `metres east of Elizabeth Street` (negative to the west) and `height m` above sea level.

## Load it

1. **Get data, Text/CSV**, and pick the file. Name the table `heights`.
2. Set `metres east of Elizabeth Street` to **Don't summarize** (**Column tools, Summarization**).
3. An **Area chart** with that column on the X axis and `height m` on the Y axis draws the valley. Set the X axis type to **Continuous**.

## Measures

```
Lowest = MIN ( heights[height m] )
Crest to the west = CALCULATE ( MAX ( heights[height m] ), heights[metres east of Elizabeth Street] < 0 )
Drop = [Crest to the west] - [Lowest]
```

With no filter, `Lowest` reads 8.2, `Crest to the west` 24.9 and `Drop` 16.7.
