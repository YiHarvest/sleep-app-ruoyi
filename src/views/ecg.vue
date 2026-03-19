<template>
  <div class="barChart"></div>
</template>

<script>
export default {
  name: "",
  props: {
    // route object
    chatData: {
      type: Array,
      default: [],
    },
  },
  data() {
    return {
      echartData: [15, 19, 24, 25, 22, 23, 26, 26, 20, 24, 29, 29],
      arr1: [70, 76, 78, 78, 73, 75, 77, 76, 73, 77, 76, 76, 79, 71, 78, 72, 75, 73, 71, 77, 74, 75, 76, 78, 77, 76, 71, 79, 79, 77, 77, 70, 78, 79, 79, 79, 71, 70, 72, 71],
      arr2:[15, 19, 17, 17, 18, 19, 17, 17, 17, 19, 15, 17, 17, 15, 15, 19, 19, 17, 18, 19, 18, 16, 17, 17, 18, 18, 17, 17, 16, 18, 17, 16, 16, 15, 15, 15, 17, 15, 15, 17]
    };
  },
  methods: {
    setChart() {
      var aData = [];
      var xAxisData = [];
      var YData = [];
      aData = this.chatData.map((item) => item.breath);
      YData = this.chatData.map((item) => item.heart);
      // for (let i = 0; i < 40; i++) {
      //   aData.push(Math.floor(Math.random() * (80 - 70) + 70)) // 直接通过索引修改原数组的值
      // }
      // for (let i = 0; i < 40; i++) {
      //   YData.push(Math.floor(Math.random() * (20 - 15) + 15)) // 直接通过索引修改原数组的值
      // }

      xAxisData = this.chatData.map((item) => item.time);
      if (window.innerWidth > 2560) {
        var fontSize = 40;
        var fontSize1 = 30;
        var fontSize2 = 20;
      } else {
        var fontSize = 31;
        var fontSize1 = 23;
        var fontSize2 = 15;
      }
      let option = {
        tooltip: {
          // 鼠标悬停到图表上时的提示框
        },
        legend: [{
          show: true,
          orient: "vertical",
          left: "10%",
          top: "13%",
          itemWidth: 30,
          itemHeight: 10,
          textStyle: {
            color: "#fff",
            fontSize: fontSize1,
          },
          itemGap: 60,
          data:['心率'],
          x:'left'
        },
        {
          show: true,
          orient: "vertical",
          right: "29%",
          top: "13%",
          itemWidth: 30,
          itemHeight: 10,
          textStyle: {
            color: "#fff",
            fontSize: fontSize1,
          },
          itemGap: 60,
          data:['呼吸'],
          x:'right'
        },
      ],
        title: {
          //设置图表的标题
          text: "睡眠数据分析",
          x: "center",
          y: "6%",
          textStyle: {
            //设置主标题的文字风格
            color: "#fff", //字体颜色
            fontSize: fontSize, //文字大小
          },
        },
        grid: {
          show: false,
          top: "38%",
          right: "5%",
          bottom: "10%",
          left: "15%",
        },
        xAxis: {
          // 柱状图的横坐标 (每一个商品分类)
          nameLocation: "center",
          nameGap: 30,
          data: xAxisData,
          splitLine: {
            show: false,
          },
          axisLabel: {
            show: false,
          },
          axisTick: {
            show: false,
          },
          axisLine: {
            show: false,
          },
        },
        yAxis: [
          {
          // 柱状图的纵坐标 (每一个分类的商品数量)
          splitLine: {
            show: false,
          },
          axisLabel: {
            show: true,
            textStyle: {
              color: "#fff", //Y轴内容文字颜色
            },
            fontSize: fontSize2,
          },
          min:0,
          max:110,
          name: "(次/分)",
          nameGap: 15,
          nameTextStyle: {
            color: "#fff",
            fontSize: fontSize2,
            align: "right",
            padding: [0, -5, 0, 0],
          },
          axisTick: {
            show: false,
          },
          axisLine: {
            show: false,
          },
        },
        {
          // 柱状图的纵坐标 (每一个分类的商品数量)
          splitLine: {
            show: false,
          },
          axisLabel: {
            show: true,
            textStyle: {
              color: "#fff", //Y轴内容文字颜色
            },
            fontSize: fontSize2,
          },
          min:0,
          max:40,
          name: "(次/分)",
          nameGap: 15,
          nameTextStyle: {
            color: "#fff",
            fontSize: fontSize2,
            align: "right",
            padding: [0, -35, 0, 0],
          },
          axisTick: {
            show: false,
          },
          axisLine: {
            show: false,
          },
       }
      ],
        series: [
          // 图表类型和数据 (每一个对象是一个图表)
          {
            name: "呼吸", // 图表系列名
            type: "line", // 图表类型 line折线图
            data: aData, // 图表数据,
            smooth: true,
            symbol: "none",
            color: "#89D4A2",
            yAxisIndex:1
          },
          {
            name: "心率", // 图表系列名
            type: "line", // 图表类型 line折线图
            data: YData, // 图表数据,
            smooth: true,
            symbol: "none",
            color: "red",
            yAxisIndex:0
          },
          // {
          //   name: "ECG信号2", // 图表系列名
          //   type: "line", // 图表类型 line折线图
          //   data: zData, // 图表数据,
          //   smooth: true,
          //   symbol: "none",
          //   color: "#F4598E",
          // },
          // {
          //   name: "ECG信号3", // 图表系列名
          //   type: "line", // 图表类型 line折线图
          //   data: vData, // 图表数据,
          //   smooth: true,
          //   symbol: "none",
          //   color: "#FFFBE0",
          // },
        ],
      };
      this.myChart = this.$echarts(this.$el);

      // this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    resize() {
      this.myChart.resize();
    },
    getNearly7Day() {
      let days = [];
      var date = new Date();
      for (let i = 0; i <= 24 * 8; i += 24) {
        //今天加上前6天
        let dateItem = new Date(date.getTime() - i * 60 * 60 * 1000); //使用当天时间戳减去以前的时间毫秒（小时*分*秒*毫秒）
        let y = dateItem.getFullYear(); //获取年份
        let m = dateItem.getMonth() + 1; //获取月份js月份从0开始，需要+1
        let d = dateItem.getDate(); //获取日期
        m = this.addDate0(m); //给为单数的月份补零
        d = this.addDate0(d); //给为单数的日期补零
        let valueItem = m + "/" + d; //组合
        days.push(valueItem); //添加至数组
      }
      return days.reverse();
    },
    //给日期加0
    addDate0(time) {
      if (time.toString().length == 1) {
        time = "0" + time.toString();
      }
      return time;
    },
    init() {
      this.setChart();
    },
  },
  mounted() {

    this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 100%;
  height: 98%;
  position: relative;
}
</style>
