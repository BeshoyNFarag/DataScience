# Pandas — Study Guide

> **Reading copy of the professor’s notebook.** This Markdown version is designed for reading and note-taking outside Jupyter.

> **Source note:** The uploaded notebook contains 48 blank code cells and 4 code cells with code. Blank cells have been omitted; no missing examples or outputs have been invented.

## Table of contents

- [DataFrames and Series](#dataframes-and-series)
- [Read and write data](#read-and-write-data)
- [Selecting columns and rows](#selecting-columns-and-rows)
- [Create, remove and rename columns](#create-remove-and-rename-columns)
- [Visualization](#visualization)
- [Sorting](#sorting)
- [Aggregation of data](#aggregation-of-data)
- [Missing values](#missing-values)
- [Merging (=joining) several tables](#merging-joining-several-tables)
- [Appending tables](#appending-tables)
- [Long format and wide format](#long-format-and-wide-format)

---

# Pandas

With Pandas (= panel data), tabular data can be handled very conveniently. More at https://pandas.pydata.org/.

Very helpful:
- https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html
- https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf

Pandas uses two important data structures:
- `Series` are 1-dimensional arrays. In contrast to Numpy arrays, however, they have an additional index that can be used to conveniently access entries. Internally, this is based on Numpy arrays.
- `DataFrame` is an entire table consisting of several series (=columns) of the same length.

## DataFrames and Series

Every column is a `Series`.

Every DataFrame (and every Series) has an **index** (row labels), displayed on the left. It is not a regular column.
By default, the index consists of the numbers 0, 1, 2, ... However, you can also set a different index.

Why is the index useful? Pandas uses it to **align** data by label, not by position.
In the following example, the two Series contain the same labels in a different order.
Adding them combines the entries with the same label.


### My notes

- 
- 
- 

## Read and write data

Pandas offers a variety of options for reading data from databases (via SQL) or from files, e.g. csv, xlsx, parquet, arrow, feather, ...

The first thing to do with every new dataset: gain an initial insight into the data.
`.info()` shows the data types and the number of non-missing values for each column.
(Since Pandas 3, text columns have the data type `str`. Older tutorials often show `object` instead.)

Reading and writing xlsx files is also no problem. Here is an example of saving the data set as xlsx. The *openpyxl* package must be installed for this.


### My notes

- 
- 
- 

## Selecting columns and rows

| Task | Syntax |
|---|---|
| one column (-> Series) | `df["col"]` |
| several columns (-> DataFrame) | `df[["col1", "col2"]]` |
| rows that fulfill a condition | `df[condition]` |
| rows *and* columns in one step | `df.loc[condition, ["col1", "col2"]]` |

### Columns

A list of column names returns a DataFrame. (Note the double brackets.)

### Rows

To select rows that fulfill a condition, write a true/false vector of the length of the DataFrame in the square brackets.
Such a vector results from a comparison (`<`, `>`, `==`, `<=`, `>=`, `!=`).

Conditions are combined with `&` (and), `|` (or) and `~` (not).
Two things to keep in mind:
- Each condition needs its own **parentheses**, because `&` and `|` bind more strongly than comparisons.
- Python's `and` / `or` do *not* work here and raise an error.

Two helpful shortcuts: `.isin()` checks for several values at once, `.isna()` (or `.notna()`) selects missing values.

### Rows and columns in one step: `.loc`

`.loc[rows, columns]` selects rows and columns at the same time. This is the pattern you will need most often.

Instead of a condition, `.loc` also accepts **index labels**. This is especially handy with a meaningful index.
(Attention: when slicing with labels, e.g. `.loc["R2-D2":"Chewbacca"]`, the end is *included*.)

For completeness: `.iloc` (= integer location) selects by **position** instead of label. Slicing works as usual in Python, i.e. the end is excluded.
In data analysis, `.iloc` is needed much less often than `.loc`.


### My notes

- 
- 
- 

## Create, remove and rename columns

When calculating new columns, the power of vectorization becomes clear.
The calculations are performed element by element for each entry. An explicit loop is not necessary.

If you want to perform complicated calculations, you can write a function and apply it to each entry using `map()` or `apply()`. More on this later!

`.drop()` removes columns. Like most Pandas methods, it does not change the DataFrame but returns a new one.
To keep the result, you have to assign it to a variable.

To rename columns, pass a dictionary with entries of the form `{"old_colname": "new_colname"}` to `.rename()`.


### My notes

- 
- 
- 

## Visualization

(Here only very briefly. Visualization gets an extra session.)


### My notes

- 
- 
- 

## Sorting

You can also sort by several columns, each with its own direction.

Sorting keeps the original index, so it is now out of order.
With `ignore_index=True`, the result gets a new index 0, 1, 2, ...
(In older code you will often see `.reset_index(drop=True)` for the same purpose.)


### My notes

- 
- 
- 

## Aggregation of data

Typical aggregation functions such as `mean()`, `sum()`, `max()`, `quantile()` ... can be called directly as methods of a `Series` or `DataFrame`.

Very often you want to perform such aggregations in groups, i.e. for each unique value of a feature.
This is known as **Split-Apply-Combine**: The overall table is split into individual tables according to the unique values of a feature,
the aggregation function is calculated for each such table and then these values are collected in a smaller table.

The square brackets directly after `.groupby()` restrict the calculation to the named columns.

You can also group by several features. The result then has a MultiIndex.

With `.agg()` you can calculate several different aggregations at once and name the resulting columns.
Each entry has the form `new_name=("column", "function")`.

Very often you want to count how often each value occurs in a column. This provides the basis for bar charts.
(By default, missing values are not counted. If you need them, use the option `dropna=False`.)

There are both `.size()` and `.count()`: `.size()` returns the number of **rows**, `.count()` the number of **non-missing values**.
The difference becomes visible for a column with missing values: Yoda has no known homeworld.


### My notes

- 
- 
- 

## Missing values

Real data almost always contains missing values (`NaN`). A good first step is to count them per column.

Depending on the situation, you can either remove the affected rows with `dropna()` or replace the missing values with `fillna()`.


### My notes

- 
- 
- 

## Merging (=joining) several tables

Very often, information is spread over several tables that share a common key.
With `merge()` you can combine them, just like a JOIN in SQL.

Our Star Wars table only contains the *name* of each character's homeworld.
More information about the planets is stored in a second table.

Both tables contain the planet name, but under different column names (`homeworld` vs. `name`).
The simplest approach is to rename the key column so that it has the same name in both tables.
(Alternatively, `merge()` accepts the arguments `left_on` and `right_on`.)

For clarity, we only keep the name and homeworld of each character.

The argument `how` determines which rows are kept.
An **inner join** (`how="inner"`, the default) only keeps rows whose key appears in *both* tables.

A **left join** keeps *all* rows of the left table.
Where no matching planet exists, the new columns are filled with `NaN`.
This is the most common join when enriching a table with additional information.

Compare both results: Yoda and Boba Fett are missing in the inner join.
Yoda has no known homeworld, and Boba Fett's homeworld Kamino is not contained in the planets table.

`how="right"` and `how="outer"` work analogously (cf. RIGHT JOIN and FULL OUTER JOIN in SQL).

In practice, you should always check which keys could not be matched.
With `indicator=True`, `merge()` adds a column `_merge` that states for each row whether it was found in both tables or only in one of them.
Here we use an outer join, so that unmatched rows from *both* sides are kept.


### My notes

- 
- 
- 

## Appending tables

The easiest way to combine two DataFrames is to simply append the rows of one to the other using `concat()`.
This is common when data of identical structure is spread over several files that should be combined into one single table.

Columns are matched by name. Columns that only exist in one of the tables (here: *BMI*) are filled with `NaN`.
With `ignore_index=True`, the result gets a new index 0, 1, 2, ... (otherwise the index values 0 and 1 would appear twice).


```python
new_characters = pd.DataFrame({
    "name"      : ["Han Solo", "Obi-Wan Kenobi"],
    "height"    : [180, 182],
    "mass"      : [80.0, 77.0],
    "sex"       : ["male", "male"],
    "eye_color" : ["brown", "blue-gray"],
    "homeworld" : ["Corellia", "Stewjon"],
    "jedi"      : [False, True]})

pd.concat([starwars, new_characters], ignore_index=True)
```


### My notes

- 
- 
- 

## Long format and wide format

There are various ways of displaying the same data in tabular form.
Depending on the application, it is necessary to switch between these forms. This is sometimes known as “pivoting”.
The best way to see this is with an example.

The following table shows the development of student numbers at TH Aschaffenburg.


```python
students = pd.read_csv("TH-Aschaffenburg.csv")
students.head()
```

For the sake of simplicity, we will initially disregard the total number of students and limit ourselves to the degree programs
*BW* (Business Administration), *SD* (Software Design) and *EIT* (Electrical Engineering and Information Technology) since the winter semester 2020/21.

(The condition on *year* compares strings alphabetically. This only works because all entries have the same format `WS yy/yy`.)


```python
small = students[
    students["degree program"].isin(["BW", "SD", "EIT"]) &
    (students["year"] >= "WS 20/21")
    ].drop(columns="students").reset_index(drop=True)
small
```

The table above contains one row for each combination of academic year and degree program.
This is called **long format**.
For time series in particular, however, it is often clearer to arrange the data differently.
In this case, we want to display the freshmen numbers of each degree program in a separate column.
This is then the **wide format**.

With the function `pivot()` you can “rotate” the table appropriately.
Here you must specify which column becomes the index, which column contains the new column names and which column contains the actual values.
The wide format may seem clearer, but has the disadvantage that you have to change the table schema when new degree programs are added.

Of course, you can also convert from wide format to long format by using `melt()`.
(First, however, we use `reset_index()` to make the index a regular column again.)
In the argument `id_vars` we list all columns that are to be kept as they are. All other columns are “melted” into two new columns:
one with the former column names and one with the values.
The new column *degree program* gets its name from the name of the column labels in the wide table. With `value_name` we name the value column.

### Optional: MultiIndex, `stack()` and `unstack()`

We had just restricted the data set to the number of freshmen and removed the *students* column.
If, on the other hand, we keep the student numbers, we can pivot both columns at once.
This results in a **MultiIndex** for the columns.


```python
small_2 = students[
    students["degree program"].isin(["BW", "SD", "EIT"]) &
    (students["year"] >= "WS 21/22")].reset_index(drop=True)

small_2_wide = small_2.pivot(index="year", columns="degree program", values=["freshmen", "students"])
small_2_wide
```

Columns of a MultiIndex are addressed either by the outer level only or by a tuple of both levels.

Closely related to `pivot()` and `melt()` are the `stack()` and `unstack()` functions.
They are particularly useful in combination with indexes and MultiIndexes.

- `stack()` pivots the column labels to a new inner index level and returns a Series (or a DataFrame).
- `unstack()` pivots the innermost index level to column labels and thus creates a DataFrame.

For the sake of clarity, let's restrict ourselves to the freshmen numbers.

Using `unstack()`, we get the original DataFrame again.
(Both `stack()` and `unstack()` accept a `level` argument if you want to pivot a different level than the innermost.)


### My notes

- 
- 
- 


---

## Extra study notes

Use this space for questions, reminders, or examples from class.


