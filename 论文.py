\documentclass[12pt]{ctexart}
\usepackage[margin=2.5cm,a4paper]{geometry}  %用于自定义页面布局（如边距、纸张大小）等
\usepackage{booktabs}  %表格使用
\usepackage[linesnumbered,ruled,vlined]{algorithm2e}
\usepackage{tabularx}  %表格自适应列宽宏包
\usepackage{array}   %表格固定列宽宏包
\usepackage{float}   %精准控制浮动体位置
\usepackage{makecell,multirow}  %在单元格内手动换行
\usepackage{graphicx}%用于图形处理
\usepackage{amsmath,amssymb,bm}%用于数学公式
\usepackage{enumitem}%用于创建有序列表（带编号的列表）的环境
\usepackage{listings}  % 用于插入和排版代码
\usepackage[table]{xcolor}  % 颜色支撑
\usepackage{unicode-math}
\usepackage{adjustbox}
\usepackage{siunitx}
\usepackage{multirow}
\definecolor{mygray}{rgb}{0.9,0.9,0.9}
\setmainfont{Times New Roman} %设置西文字体
\setmathfont{XITS Math}  % 匹配 Times 风格的数学字体
\ctexset{
    section = {
        format = \zihao{4}\heiti\centering, % 四号黑体居中
        name = {,、}, % 标题编号后缀
        number = \chinese{section} % 设置章节编号为中文
    },
    subsection = {
        format = \heiti\zihao{-4}\raggedright, % 小四黑体左对齐
    },
    subsubsection = {
        format = \heiti\zihao{-4}\raggedright,
    }
}
\renewcommand\theequation{\arabic{section}.\arabic{equation}}%将公式编号格式修改为 章节号.公式号（例如 1.1, 1.2）。
\linespread{1.0}\selectfont %修改行距并且立刻执行命令
\pagestyle{plain}   %设置页面形式为无页眉，页脚显示页码
\renewcommand{\abstractname}{\textbf{\zihao{4}摘要}}  %将摘要本身改为四号黑体
\title{\heiti\zihao{3}本文研究标题}   %修改标题格式
\author{}            %隐藏作者信息
\date{}        %隐藏时间
\definecolor{headerbg}{RGB}{234,242,255}
\lstset{
language=Python, % 根据需要更改编程语言
 basicstyle=\ttfamily\small, % 代码字体和大小
 keywordstyle=\bfseries\color{blue}, % 关键字样式
 commentstyle=\itshape\color{orange}, % 注释样式
  stringstyle=\color{red}, % 字符串样式
 numbers=left, % 行号位置
 numberstyle=\tiny\color{gray}, % 行号样式
 stepnumber=1, % 行号步长
 numbersep=5pt, % 行号与代码的距离
 showspaces=false, % 是否显示空格
 showstringspaces=false, % 是否显示字符串中的空格
breaklines=true, % 自动换行
 captionpos=b, % 标题位置（b表示底部）
 frame=single, % 代码框样式（可选：none, leftline, topline, bottomline, single, linesnumbered, shadowbox等）
 tabsize=4, % Tab键对应的空格数
}
\begin{document}
\maketitle       %制作title
\setcounter{page}{1}     %本命令所在页为第一页
\vspace{-6em}       %调整标题与摘要间距离
\begin{abstract}

\noindent\textbf{关键词}：    %取消关键词缩进

\end{abstract}
\newpage	%结束摘要，开启新的一页
\section{问题重述}
\subsection{问题背景}
\subsection{问题重述}
\textbf{问题一:}

\textbf{问题二:}

\textbf{问题三:}
\section{模型假设}
\begin{enumerate}
\item 假设一
\item 假设二
\item 假设三
\end{enumerate}

\section{符号说明}
    \begin{table}[H]
    \centering
    \label{tab:notations}
    \renewcommand{\arraystretch}{1.2} % 增加行高
    \setlength{\tabcolsep}{4pt} % 减少列间空白
    \begin{tabularx}{\textwidth}{>{\raggedright}p{3.5cm}>{\raggedright}Xc}
    \toprule
    \textbf{符号} & \textbf{含义描述} & \textbf{单位/域} \\
    \midrule
    $v$  & 速度 & $m/s$ \\
    $t$  & 时间 & $s$ \\
    \bottomrule
    \end{tabularx}\caption{主要数学符号及其定义}
    \end{table}
\section{问题分析}
\subsection{问题一的分析}

\subsection{问题二的分析}

\subsection{问题三的分析}


\section{问题一模型的建立与求解}

\subsection{问题一模型的建立}


\subsubsection{XX模型的建立}


\subsubsection{XX模型的建立}


\subsubsection{模型的整合}


\subsection{问题一模型的求解}

\subsubsection{算法设计}


\subsubsection{结果展示}


\subsubsection{结果和误差分析}


\section{问题二模型的建立与求解}

\subsubsection{XX模型的建立}


\subsubsection{XX模型的建立}


\subsubsection{模型的整合}


\subsection{问题一模型的求解}

\subsubsection{算法设计}


\subsubsection{结果展示}


\subsubsection{结果和误差分析}


\section{问题三模型的建立与求解}

\subsubsection{XX模型的建立}


\subsubsection{XX模型的建立}


\subsubsection{模型的整合}


\subsection{问题一模型的求解}


\subsubsection{算法设计}


\subsubsection{结果展示}


\subsubsection{结果和误差分析}


\section{模型的评价与推广}


\subsection{模型优点}

\subsection{模型不足}

\section*{参考文献}

\newpage
\centering{\textbf{\zihao{4}{附录}}}
\begin{appendix}
\section{支撑材料目录}

\section{求解程序}
\begin{table}[htbp]
    \renewcommand{\arraystretch}{1.5}
    \centering
    \begin{tabularx}{1\textwidth}{|*{6}{X|}}
    \hline
    \rowcolor{mygray}
    序号 & 1 & 文件名 & xxx & 说明 & 问题一函数 \\
    \hline
    \end{tabularx}
\end{table}
\vspace{-0.5cm}
\begin{lstlisting}[caption={问题一的代码文件}, label={lst:问题一}]
    import numpy as np
    import pandas as pd
    import math
    from matplotlib import pyplot as plt
            \end{lstlisting}
\end{appendix}
\end{document}

