import pandas as pd
# First DataFrame: staff information
staff_df = pd.DataFrame({
    "Name": ["Kelly", "Sally", "James"],
    "Role": ["Director of HR", "Course liasion", "Grader"]
})

# Second DataFrame: student information
student_df = pd.DataFrame({
    "Name": ["James", "Mike", "Sally"],
    "School": ["Business", "Law", "Engineering"]
})

# # Q1: Merge both DataFrames with default (inner) join on Name
# result_merge = pd.merge(staff_df,student_df,how='inner',on='Name')
# print(result_merge)

# # Q2: Merge with outer join to keep all names.
# result_merge = pd.merge(staff_df, student_df,how='outer',on='Name')
# print(result_merge)

# # Q3: Merge with left join (keep all staff).
# result_merge = pd.merge(staff_df, student_df, how='left',on='Name')
# print(result_merge)

# # Q4: Merge with right join (keep all students).
# result_merge = pd.merge(staff_df, student_df, how='right',on='Name')
# print(result_merge)

# # Q5: Merge on different column names
# staff_df2 = staff_df.rename(columns={"Name": "Employee"})
# result_diff = pd.merge(staff_df2, student_df, left_on="Employee", right_on="Name", how="inner")
# print(result_diff)

# # Q6: Concatenate staff and student DataFrames vertically.
# concat_df = pd.concat([staff_df, student_df], axis=0, ignore_index=True, sort=False)
# print(concat_df)

# # Q7: Join using index instead of columns.
# staff_df_indexed = staff_df.set_index("Name")
# student_df_indexed = student_df.set_index("Name")

# result_join = staff_df_indexed.join(student_df_indexed, how="inner")
# print(result_join)