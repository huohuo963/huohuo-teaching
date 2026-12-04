/*
 * 教材目录（2024 新版人教版，按用户提供的逐节目录整理）
 * 册 → 章 → 节（含三级小节、阅读与思考、实验与探究、观察与猜想、
 * 信息技术应用、数学活动/小结/复习题、综合与实践、课题学习）
 *
 * type 取值：sec（正文，默认）/ reading / experiment / inquiry / tech / review / project
 * ready: true 表示该节已有模型，模型路径固定为 models/<册>/<两位章号>/<节 id>.html
 */
window.CURRICULUM = [
  {
    id: "7a", name: "七年级上册", short: "七上",
    chapters: [
      {
        no: 1, title: "有理数",
        sections: [
          { id: "1.1", title: "正数和负数", ready: true },
          { id: "1.1-rd", title: "用正负数表示允许偏差", type: "reading" },
          {
            id: "1.2", title: "有理数及其大小比较",
            children: [
              { id: "1.2.1", title: "有理数的概念", ready: true },
              { id: "1.2.2", title: "数轴", ready: true },
              { id: "1.2.3", title: "相反数", ready: true },
              { id: "1.2.4", title: "绝对值", ready: true },
              { id: "1.2.5", title: "有理数的大小比较", ready: true }
            ]
          },
          { id: "1.2-rd", title: "图说数学史：漫漫长路识负数", type: "reading" },
          { id: "1-rv", title: "数学活动、小结、复习题1", type: "review" }
        ]
      },
      {
        no: 2, title: "有理数的运算",
        sections: [
          {
            id: "2.1", title: "有理数的加法与减法",
            children: [
              { id: "2.1.1", title: "有理数的加法", ready: true },
              { id: "2.1.2", title: "有理数的减法", ready: true }
            ]
          },
          {
            id: "2.2", title: "有理数的乘法与除法",
            children: [
              { id: "2.2.1", title: "有理数的乘法", ready: true },
              { id: "2.2.2", title: "有理数的除法", ready: true }
            ]
          },
          {
            id: "2.3", title: "有理数的乘方",
            children: [
              { id: "2.3.1", title: "乘方", ready: true },
              { id: "2.3.2", title: "科学记数法", ready: true },
              { id: "2.3.3", title: "近似数", note: "按规划并入 2.3.2《科学记数法》的最后一屏（精确度与有效数字），不单独建模。请从 2.3.2 进入。" }
            ]
          },
          { id: "2-rd", title: "我国古代正负数加减法则", type: "reading" },
          { id: "2-rv", title: "数学活动、小结、复习题2", type: "review" },
          { id: "2-pj", title: "进位制的认识与探究", type: "project" }
        ]
      },
      {
        no: 3, title: "代数式",
        sections: [
          { id: "3.1", title: "列代数式表示数量关系", ready: true },
          { id: "3-rd", title: "数字1与字母x的对话", type: "reading" },
          { id: "3.2", title: "代数式的值", ready: true },
          { id: "3-rv", title: "数学活动、小结、复习题3", type: "review" }
        ]
      },
      {
        no: 4, title: "整式的加减",
        sections: [
          { id: "4.1", title: "整式", ready: true },
          { id: "4.2", title: "整式的加法与减法", ready: true },
          { id: "4-tc", title: "用电子表格进行数据计算", type: "tech" },
          { id: "4-rv", title: "数学活动（月历中的奥秘、被3整除的规律）、小结、复习题4", type: "review" }
        ]
      },
      {
        no: 5, title: "一元一次方程",
        sections: [
          {
            id: "5.1", title: "方程",
            children: [
              { id: "5.1.1", title: "从算式到方程", ready: true },
              { id: "5.1.2", title: "等式的性质", ready: true }
            ]
          },
          { id: "5.2", title: "解一元一次方程", ready: true },
          { id: "5-ex", title: "探究与发现 无限循环小数化分数", type: "experiment" },
          { id: "5.3", title: "实际问题与一元一次方程", ready: true },
          { id: "5-rd", title: "初步认识数学模型", type: "reading" },
          { id: "5-rv", title: "数学活动（阶梯计价、木杆挂重物）、小结、复习题5", type: "review" }
        ]
      },
      {
        no: 6, title: "几何图形初步",
        sections: [
          {
            id: "6.1", title: "几何图形",
            children: [
              { id: "6.1.1", title: "立体图形与平面图形", ready: true },
              { id: "6.1.2", title: "点、线、面、体", ready: true }
            ]
          },
          { id: "6.1-rd", title: "图说数学史 几何的起源", type: "reading" },
          {
            id: "6.2", title: "直线、射线、线段",
            children: [
              { id: "6.2.1", title: "直线、射线、线段", ready: true },
              { id: "6.2.2", title: "线段的比较与运算", ready: true }
            ]
          },
          { id: "6.2-rd", title: "阅读与思考 长度的测量", type: "reading" },
          {
            id: "6.3", title: "角",
            children: [
              { id: "6.3.1", title: "角的概念", ready: true },
              { id: "6.3.2", title: "角的比较与运算", ready: true },
              { id: "6.3.3", title: "余角和补角", ready: true }
            ]
          },
          { id: "6.3-rd", title: "阅读与思考 角的度量", type: "reading" },
          { id: "6-rv", title: "小结、复习题6", type: "review" },
          { id: "6-pj", title: "综合与实践 设计学校田径运动会比赛场地", type: "project" }
        ]
      }
    ]
  },
  {
    id: "7b", name: "七年级下册", short: "七下",
    chapters: [
      {
        no: 7, title: "相交线与平行线",
        sections: [
          {
            id: "7.1", title: "相交线",
            children: [
              { id: "7.1.1", title: "两条直线相交", ready: true },
              { id: "7.1.2", title: "两条直线垂直", ready: true },
              { id: "7.1.3", title: "两条直线被第三条直线所截", ready: true }
            ]
          },
          {
            id: "7.2", title: "平行线",
            children: [
              { id: "7.2.1", title: "平行线的概念", ready: true },
              { id: "7.2.2", title: "平行线的判定", ready: true },
              { id: "7.2.3", title: "平行线的性质", ready: true }
            ]
          },
          { id: "7.3", title: "定义、命题、定理", ready: true },
          { id: "7.4", title: "平移", ready: true },
          { id: "7-rv", title: "小结、复习题7", type: "summary" }
        ]
      },
      {
        no: 8, title: "实数",
        sections: [
          { id: "8.1", title: "平方根", ready: true },
          { id: "8.2", title: "立方根", ready: true },
          { id: "8.3", title: "实数及其简单运算", ready: true },
          { id: "8-rd", title: "阅读与思考 为什么√2不是有理数", type: "reading", ready: true },
          { id: "8-rv", title: "数学活动、小结、复习题8", type: "review" }
        ]
      },
      {
        no: 9, title: "平面直角坐标系",
        sections: [
          {
            id: "9.1", title: "用坐标描述平面内点的位置",
            children: [
              { id: "9.1.1", title: "平面直角坐标系的概念", ready: true },
              { id: "9.1.2", title: "用坐标描述简单几何图形", ready: true }
            ]
          },
          {
            id: "9.2", title: "坐标方法的简单应用",
            children: [
              { id: "9.2.1", title: "用坐标表示地理位置", ready: true },
              { id: "9.2.2", title: "用坐标表示平移", ready: true }
            ]
          },
          { id: "9-rd", title: "阅读与思考 用经纬度表示地理位置", type: "reading" },
          { id: "9-rv", title: "数学活动、小结、复习题9", type: "review" }
        ]
      },
      {
        no: 10, title: "二元一次方程组",
        sections: [
          { id: "10.1", title: "二元一次方程组的概念", ready: true },
          {
            id: "10.2", title: "消元——解二元一次方程组",
            children: [
              { id: "10.2.1", title: "代入消元法", ready: true },
              { id: "10.2.2", title: "加减消元法", ready: true }
            ]
          },
          { id: "10.3", title: "实际问题与二元一次方程组", ready: true },
          { id: "10.4", title: "*10.4 三元一次方程组的解法", note: "选学内容，1 屏骨架：三元 → 二元 → 一元。", ready: true },
          { id: "10-rd", title: "阅读与思考 一次方程组的古今表示及解法", type: "reading" },
          { id: "10-rv", title: "数学活动、小结、复习题10", type: "review" }
        ]
      },
      {
        no: 11, title: "不等式与不等式组",
        sections: [
          {
            id: "11.1", title: "不等式",
            children: [
              { id: "11.1.1", title: "不等式及其解集", ready: true },
              { id: "11.1.2", title: "不等式的性质", ready: true }
            ]
          },
          { id: "11-rd", title: "阅读与思考 用求差法比较大小", type: "reading" },
          { id: "11.2", title: "一元一次不等式", ready: true },
          { id: "11.3", title: "一元一次不等式组", ready: true },
          { id: "11-rv", title: "数学活动、小结、复习题11", type: "review" },
          { id: "11-pj", title: "综合与实践 低碳生活", type: "project" }
        ]
      },
      {
        no: 12, title: "数据的收集、整理与描述",
        sections: [
          {
            id: "12.1", title: "统计调查",
            children: [
              { id: "12.1.1", title: "全面调查", ready: true },
              { id: "12.1.2", title: "抽样调查", ready: true }
            ]
          },
          {
            id: "12.2", title: "用统计图描述数据",
            children: [
              { id: "12.2.1", title: "扇形图、条形图和折线图", ready: true },
              { id: "12.2.2", title: "直方图", ready: true },
              { id: "12.2.3", title: "趋势图", ready: true }
            ]
          },
          { id: "12-rv", title: "数学活动、小结、复习题12", type: "review" },
          { id: "12-pj", title: "综合与实践 白昼时长的规律探究", type: "project" }
        ]
      }
    ]
  },
  {
    id: "8a", name: "八年级上册", short: "八上",
    chapters: [
      {
        no: 13, title: "三角形",
        sections: [
          { id: "13.1", title: "三角形的概念", ready: true },
          {
            id: "13.2", title: "与三角形有关的线段",
            children: [
              { id: "13.2.1", title: "三角形的边", ready: true },
              { id: "13.2.2", title: "三角形的中线、角平分线、高", ready: true }
            ]
          },
          {
            id: "13.3", title: "三角形的内角与外角",
            children: [
              { id: "13.3.1", title: "三角形的内角", ready: true },
              { id: "13.3.2", title: "三角形的外角", ready: true }
            ]
          },
          { id: "13-rd", title: "阅读与思考 为什么要证明", type: "reading" },
          { id: "13-rv", title: "数学活动、小结、复习题13", type: "review" },
          { id: "13-pj", title: "综合与实践 确定匀质薄板的重心位置", type: "project" }
        ]
      },
      {
        no: 14, title: "全等三角形",
        sections: [
          { id: "14.1", title: "全等三角形", ready: true },
          {
            id: "14.2", title: "三角形全等的判定",
            children: [
              { id: "14.2.1", title: "用 SAS 判定", ready: true },
              { id: "14.2.2", title: "用 ASA、AAS 判定", ready: true },
              { id: "14.2.3", title: "用 SSS 判定与尺规作图", ready: true },
              { id: "14.2.4", title: "用 HL 判定直角三角形全等", ready: true }
            ]
          },
          {
            id: "14.3", title: "角的平分线",
            children: [
              { id: "14.3.1", title: "角平分线的性质", ready: true },
              { id: "14.3.2", title: "角平分线的判定", ready: true }
            ]
          },
          { id: "14-it", title: "信息技术应用", type: "reading" },
          { id: "14-rd", title: "图说数学史 公理化方法", type: "reading" },
          { id: "14-rv", title: "数学活动、小结、复习题14", type: "review" }
        ]
      },
      {
        no: 15, title: "轴对称",
        sections: [
          {
            id: "15.1", title: "图形的轴对称",
            children: [
              { id: "15.1.1", title: "轴对称及其性质", ready: true },
              { id: "15.1.2", title: "线段的垂直平分线", ready: true }
            ]
          },
          {
            id: "15.2", title: "画轴对称的图形",
            children: [
              { id: "15.2.1", title: "画轴对称的图形", ready: true },
              { id: "15.2.2", title: "用坐标表示轴对称", ready: true }
            ]
          },
          {
            id: "15.3", title: "等腰三角形",
            children: [
              { id: "15.3.1", title: "等腰三角形", ready: true },
              { id: "15.3.2", title: "等边三角形", ready: true }
            ]
          },
          { id: "15.sp", title: "综合与实践 最短路径问题", type: "project", ready: true },
          { id: "15-ex", title: "探究与发现 三角形中边与角之间的不等关系", type: "reading" },
          { id: "15-rv", title: "数学活动、小结、复习题15", type: "review" }
        ]
      },
      {
        no: 16, title: "整式的乘法",
        sections: [
          {
            id: "16.1", title: "幂的运算",
            children: [
              { id: "16.1.1", title: "同底数幂的乘法", ready: true },
              { id: "16.1.2", title: "幂的乘方与积的乘方", ready: true }
            ]
          },
          {
            id: "16.2", title: "整式的乘法",
            children: [
              { id: "16.2.1", title: "单项式乘单项式、单项式乘多项式", ready: true },
              { id: "16.2.2", title: "多项式乘多项式", ready: true }
            ]
          },
          {
            id: "16.3", title: "乘法公式",
            children: [
              { id: "16.3.1", title: "平方差公式", ready: true },
              { id: "16.3.2", title: "完全平方公式", ready: true }
            ]
          },
          { id: "16-rd", title: "阅读与思考 杨辉三角", type: "reading" },
          { id: "16-rv", title: "数学活动、小结、复习题16", type: "review" }
        ]
      },
      {
        no: 17, title: "因式分解",
        sections: [
          { id: "17.1", title: "用提公因式法分解因式", ready: true },
          { id: "17.2", title: "用公式法分解因式", ready: true },
          { id: "17-rd", title: "阅读与思考 x²+(p+q)x+pq 型式子", type: "reading" },
          { id: "17-rv", title: "数学活动、小结、复习题17", type: "review" }
        ]
      },
      {
        no: 18, title: "分式",
        sections: [
          {
            id: "18.1", title: "分式及其基本性质",
            children: [
              { id: "18.1.1", title: "从分数到分式", ready: true },
              { id: "18.1.2", title: "分式的基本性质", ready: true }
            ]
          },
          { id: "18.2", title: "分式的乘法与除法", ready: true },
          {
            id: "18.3", title: "分式的加法与减法",
            children: [
              { id: "18.3.1", title: "同分母分式的加减", ready: true },
              { id: "18.3.2", title: "异分母分式的加减", ready: true }
            ]
          },
          { id: "18.4", title: "整数指数幂", ready: true },
          { id: "18.5", title: "分式方程", ready: true },
          { id: "18-rv", title: "数学活动、小结、复习题18", type: "review" }
        ]
      }
    ]
  },
  {
    id: "8b", name: "八年级下册", short: "八下",
    chapters: [
      {
        no: 19, title: "二次根式",
        sections: [
          {
            id: "19.1", title: "二次根式及其性质",
            children: [
              { id: "19.1.1", title: "二次根式的概念", ready: true },
              { id: "19.1.2", title: "二次根式的性质", ready: true }
            ]
          },
          {
            id: "19.2", title: "二次根式的乘法与除法",
            children: [
              { id: "19.2.1", title: "二次根式的乘法与化简", ready: true },
              { id: "19.2.2", title: "二次根式的除法与分母有理化", ready: true }
            ]
          },
          {
            id: "19.3", title: "二次根式的加法与减法",
            children: [
              { id: "19.3.1", title: "同类二次根式", ready: true },
              { id: "19.3.2", title: "二次根式的混合运算", ready: true }
            ]
          },
          { id: "19-rd", title: "阅读与思考 海伦-秦九韶公式", type: "reading" },
          { id: "19-rv", title: "数学活动（纸张规格的奥秘）、小结、复习题19", type: "review" }
        ]
      },
      {
        no: 20, title: "勾股定理",
        sections: [
          {
            id: "20.1", title: "勾股定理及其应用",
            children: [
              { id: "20.1.1", title: "勾股定理的探究", ready: true },
              { id: "20.1.2", title: "勾股定理的应用", ready: true }
            ]
          },
          {
            id: "20.2", title: "勾股定理的逆定理及其应用",
            children: [
              { id: "20.2.1", title: "勾股定理的逆定理", ready: true },
              { id: "20.2.2", title: "逆定理的综合应用", ready: true }
            ]
          },
          { id: "20-rd", title: "阅读与思考 勾股定理的证明", type: "reading", ready: true },
          { id: "20-rv", title: "图说数学史、数学活动、小结、复习题20", type: "review" }
        ]
      },
      {
        no: 21, title: "四边形",
        sections: [
          {
            id: "21.1", title: "四边形及多边形",
            children: [
              { id: "21.1.1", title: "四边形及其内角和", ready: true },
              { id: "21.1.2", title: "多边形及其内角和", ready: true }
            ]
          },
          {
            id: "21.2", title: "平行四边形",
            children: [
              { id: "21.2.1", title: "平行四边形的性质", ready: true },
              { id: "21.2.2", title: "平行四边形的判定", ready: true },
              { id: "21.2.3", title: "三角形的中位线" }
            ]
          },
          {
            id: "21.3", title: "特殊的平行四边形",
            children: [
              { id: "21.3.1", title: "矩形", ready: true },
              { id: "21.3.2", title: "菱形", ready: true },
              { id: "21.3.3", title: "正方形", ready: true }
            ]
          },
          { id: "21-rv", title: "数学活动、小结、复习题21", type: "review" }
        ]
      },
      {
        no: 22, title: "函数",
        sections: [
          {
            id: "22.1", title: "函数的概念",
            children: [
              { id: "22.1.1", title: "变量、常量与函数的概念", ready: true }
            ]
          },
          {
            id: "22.2", title: "函数的表示",
            children: [
              { id: "22.2.1", title: "三种表示与描点法", ready: true }
            ]
          },
          { id: "22-rd", title: "函数概念的发展", type: "reading" },
          { id: "22-rv", title: "数学活动、小结、复习题22", type: "review" }
        ]
      },
      {
        no: 23, title: "一次函数",
        sections: [
          {
            id: "23.1", title: "一次函数的概念",
            children: [
              { id: "23.1.1", title: "一次函数的概念", ready: true }
            ]
          },
          {
            id: "23.2", title: "一次函数的图象和性质",
            children: [
              { id: "23.2.1", title: "图象和性质", ready: true }
            ]
          },
          { id: "23.3", title: "一次函数与方程(组)、不等式", ready: true },
          { id: "23.4", title: "实际问题与一次函数", ready: true },
          { id: "23-rv", title: "数学活动、小结、复习题23", type: "review" }
        ]
      },
      {
        no: 24, title: "数据的分析",
        sections: [
          {
            id: "24.1", title: "数据的集中趋势",
            children: [
              { id: "24.1.1", title: "平均数、加权平均数", ready: true },
              { id: "24.1.2", title: "中位数和众数", ready: true }
            ]
          },
          { id: "24.2", title: "数据的离散程度", ready: true },
          { id: "24.3", title: "数据的四分位数", ready: true },
          { id: "24.4", title: "数据的分组", ready: true },
          { id: "24-rd", title: "数据的波动", type: "reading" },
          { id: "24-rv", title: "数学活动、小结、复习题24", type: "review" },
          { id: "24-pj", title: "学生体质健康调查与分析", type: "project" }
        ]
      }
    ]
  },
  {
    id: "9a", name: "九年级上册", short: "九上",
    chapters: [
      {
        no: 25, title: "一元二次方程",
        sections: [
          { id: "25.1", title: "一元二次方程的概念", ready: true },
          {
            id: "25.2", title: "降次——解一元二次方程",
            children: [
              { id: "25.2.1", title: "配方法", ready: true },
              { id: "25.2.2", title: "公式法", ready: true },
              { id: "25.2.3", title: "因式分解法", ready: true },
              { id: "25.2.4", title: "根与系数的关系", ready: true }
            ]
          },
          { id: "25.3", title: "实际问题与一元二次方程", ready: true },
          { id: "25-rd", title: "阅读与思考 一元二次方程与黄金分割数", type: "reading" },
          { id: "25-rv", title: "数学活动、小结、复习题25", type: "review" }
        ]
      },
      {
        no: 26, title: "二次函数",
        sections: [
          { id: "26.1", title: "二次函数的概念", ready: true },
          {
            id: "26.2", title: "二次函数的图象和性质",
            children: [
              { id: "26.2.1", title: "y＝ax² 的图象和性质", ready: true },
              { id: "26.2.2", title: "y＝a(x−h)²＋k 的图象和性质", ready: true },
              { id: "26.2.3", title: "y＝ax²＋bx＋c 的图象和性质", ready: true }
            ]
          },
          { id: "26.3", title: "二次函数与一元二次方程", ready: true },
          { id: "26.4", title: "实际问题与二次函数", ready: true },
          { id: "26-rd", title: "阅读与思考 生活中的抛物线", type: "reading" },
          { id: "26-rv", title: "数学活动、小结、复习题26", type: "review" }
        ]
      },
      {
        no: 27, title: "旋转",
        sections: [
          {
            id: "27.1", title: "图形的旋转",
            children: [
              { id: "27.1.1", title: "旋转的概念与三要素", ready: true },
              { id: "27.1.2", title: "旋转的性质与作图", ready: true }
            ]
          },
          {
            id: "27.2", title: "中心对称",
            children: [
              { id: "27.2.1", title: "中心对称", ready: true },
              { id: "27.2.2", title: "中心对称图形", ready: true },
              { id: "27.2.3", title: "关于原点对称的点的坐标", ready: true }
            ]
          },
          { id: "27-rd", title: "旋转对称图形", type: "reading" },
          { id: "27-rv", title: "数学活动、小结、复习题27", type: "review" }
        ]
      },
      {
        no: 28, title: "圆",
        sections: [
          {
            id: "28.1", title: "圆的有关概念",
            children: [
              { id: "28.1.1", title: "圆、弦、直径、弧、等圆、等弧", ready: true },
              { id: "28.1.2", title: "过三点的圆（点与圆的位置关系、外接圆）", ready: true }
            ]
          },
          {
            id: "28.2", title: "圆的有关性质",
            children: [
              { id: "28.2.1", title: "垂直于弦的直径（垂径定理）", ready: true },
              { id: "28.2.2", title: "弧、弦、圆心角关系", ready: true },
              { id: "28.2.3", title: "圆周角定理、直径所对圆周角", ready: true }
            ]
          },
          { id: "28.3", title: "弧长和扇形面积", ready: true },
          { id: "28-rd", title: "圆周率π", type: "reading" },
          { id: "28-rv", title: "数学活动、小结、复习题28", type: "review" }
        ]
      },
      {
        no: 29, title: "直线与圆的位置关系",
        sections: [
          { id: "29.1", title: "直线和圆的位置关系、切线判定与性质", ready: true },
          { id: "29.2", title: "切线长定理、三角形内切圆、内心", ready: true },
          { id: "29.3", title: "正多边形和圆", ready: true },
          { id: "29-rv", title: "数学活动、小结、复习题29", type: "review" }
        ]
      }
    ]
  },
  {
    id: "9b", name: "九年级下册", short: "九下",
    chapters: [
      {
        no: 30, title: "反比例函数",
        sections: [
          {
            id: "30.1", title: "反比例函数",
            children: [
              { id: "30.1.1", title: "反比例函数的概念", ready: true },
              { id: "30.1.2", title: "反比例函数的图象和性质", ready: true }
            ]
          },
          { id: "30.2", title: "实际问题与反比例函数", ready: true },
          { id: "30-rd", title: "生活中的反比例关系", type: "reading" },
          { id: "30-rv", title: "数学活动、小结、复习题30", type: "review" }
        ]
      },
      {
        no: 31, title: "相似",
        sections: [
          {
            id: "31.1", title: "图形的相似",
            children: [
              { id: "31.1.1", title: "相似图形、相似多边形" },
              { id: "31.1.2", title: "成比例线段" }
            ]
          },
          {
            id: "31.2", title: "相似三角形",
            children: [
              { id: "31.2.1", title: "相似三角形判定（AA、SAS、SSS）" },
              { id: "31.2.2", title: "相似三角形性质" },
              { id: "31.2.3", title: "相似三角形应用举例" }
            ]
          },
          {
            id: "31.3", title: "位似",
            children: [
              { id: "31.3.1", title: "位似图形概念" },
              { id: "31.3.2", title: "坐标系下位似、坐标变化" }
            ]
          },
          { id: "31-tc", title: "探索位似性质", type: "tech" },
          { id: "31-rv", title: "数学活动、小结、复习题31", type: "review" }
        ]
      },
      {
        no: 32, title: "锐角三角函数",
        sections: [
          {
            id: "32.1", title: "锐角三角函数",
            children: [
              { id: "32.1.1", title: "正弦sinA" },
              { id: "32.1.2", title: "余弦cosA、正切tanA" },
              { id: "32.1.3", title: "特殊角三角函数值（30°、45°、60°）" }
            ]
          },
          {
            id: "32.2", title: "解直角三角形",
            children: [
              { id: "32.2.1", title: "解直角三角形" },
              { id: "32.2.2", title: "解直角三角形应用：仰角俯角、坡度坡角、方位角" }
            ]
          },
          { id: "32-rd", title: "山坡的高度", type: "reading" },
          { id: "32-rv", title: "数学活动、小结、复习题32", type: "review" }
        ]
      },
      {
        no: 33, title: "投影与视图",
        sections: [
          {
            id: "33.1", title: "投影",
            children: [
              { id: "33.1.1", title: "平行投影、中心投影" },
              { id: "33.1.2", title: "正投影" }
            ]
          },
          {
            id: "33.2", title: "三视图",
            children: [
              { id: "33.2.1", title: "主视图、俯视图、左视图画法" },
              { id: "33.2.2", title: "由三视图还原几何体、计算" }
            ]
          },
          { id: "33.3", title: "课题学习：制作立体模型", type: "project" },
          { id: "33-rd", title: "视图的产生与应用", type: "reading" },
          { id: "33-rv", title: "数学活动、小结、复习题33", type: "review" },
          { id: "33-pj", title: "建筑中的数学；随机事件的概率", type: "project" }
        ]
      },
      {
        no: 34, title: "随机事件的概率",
        sections: [
          {
            id: "34.1", title: "随机事件与概率",
            children: [
              { id: "34.1.1", title: "随机事件", ready: true },
              { id: "34.1.2", title: "概率", ready: true }
            ]
          },
          {
            id: "34.2", title: "用列举法求概率",
            children: [
              { id: "34.2.1", title: "列表法", ready: true },
              { id: "34.2.2", title: "树状图", ready: true }
            ]
          },
          { id: "34.3", title: "用频率估计概率", ready: true },
          { id: "34-rd", title: "概率与中奖", type: "reading" },
          { id: "34-rv", title: "数学活动、小结、复习题34", type: "review" }
        ]
      }
    ]
  }
];
