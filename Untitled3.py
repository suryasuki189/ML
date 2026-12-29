{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyNAffwc8fJdYlIFPLnRYmom",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/suryasuki189/ML/blob/main/Untitled3.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 1,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "VVEUiACSMLJg",
        "outputId": "4c8d651c-a2d1-48eb-fa8f-b887d1a77aa6"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Slope: 2.0\n",
            "Intercept: 0.0\n",
            "Predicted value: 12.0\n"
          ]
        }
      ],
      "source": [
        "from sklearn.linear_model import LinearRegression\n",
        "\n",
        "x = [[1], [2], [3], [4], [5]]\n",
        "\n",
        "y = [2, 4, 6, 8, 10]\n",
        "model = LinearRegression()\n",
        "model.fit(x,y)\n",
        "m = model.coef_[0]\n",
        "c = model.intercept_\n",
        "print(\"Slope:\", m)\n",
        "print(\"Intercept:\", c)\n",
        "prediction = model.predict([[6]])\n",
        "print(\"Predicted value:\", prediction[0])"
      ]
    }
  ]
}