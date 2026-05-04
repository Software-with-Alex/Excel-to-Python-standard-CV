# # import pandas as pd

# # df = pd.read_excel(
# #     "dataFiles/06+-+Orange+Trees+-+Descriptive+Stats.xlsx", sheet_name="Orange",
# #     usecols= "B:D",
# #     nrows= 31
# #     )

# # print(df["Tree"].range())
# # Range, Sum, Count exel translation to Python 
# # rangeDf = df["Tree"].max() - df["Tree"].min()
# # sumDf = df["Tree"].sum()
# # countsOfDf = df["Tree"].count()
# # print(rangeDf,sumDf,countsOfDf)

# # df = pd.read_excel("dataFiles/06+-+Orange+Trees+-+Descriptive+Stats.xlsx",
# #     sheet_name="Descriptives",
# #     usecols="C:D",
# #     nrows= 1032)
    
# # print(df["Data 1"].head().describe())
# import pandas as pd

# # load data
# df = pd.read_excel(
#     "dataFiles/06+-+Orange+Trees+-+Descriptive+Stats.xlsx",
#     sheet_name="Orange",
#     usecols="B:D"
# )
# # dfData1mean = df["Data 1"].mean()
# # dfData2Std = df["Data 1"].std();
# # cvData1 = dfData2Std / dfData1mean

# def cv(stdData,meanData):
#      return stdData / meanData
# print(cv(5,7))

# # print(cvData1)
# # print(df["age"].describe())