import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


file = pd.read_csv('iris.csv')
file.shape
file.info()
file.describe()

# plt.hist(file['sepal_length'], bins=20)
# plt.xlabel("Sepal Length")
# plt.ylabel("Frequency")
# plt.title("Histogram of Sepal Length")
# plt.show()

# sns.kdeplot(file['sepal_length'], fill=True)
# plt.title("PDF of Sepal Length")
# plt.show()

# sorted_data = np.sort(file['sepal_length'])
# cdf = np.arange(len(sorted_data)) / float(len(sorted_data))

# plt.plot(sorted_data, cdf)
# plt.xlabel("Sepal Length")
# plt.ylabel("CDF")
# plt.title("CDF of Sepal Length")
# plt.show()

# sns.boxplot(x=file['sepal_length'])
# plt.title("Box Plot of Sepal Length")
# plt.show()

# sns.violinplot(x=file['sepal_length'])
# plt.title("Violin Plot of Sepal Length")
# plt.show()

# sns.scatterplot(x='sepal_length', y='petal_length', hue='species', data=file)
# plt.title("Sepal vs Petal Length")
# plt.show()

# corr = file.corr(numeric_only=True)

# sns.heatmap(corr, annot=True, cmap='coolwarm')
# plt.title("Correlation Heatmap")
# plt.show()

sns.pairplot(file, hue='species')
plt.show()