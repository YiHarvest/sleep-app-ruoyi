<template>
  <div class="barChart" v-if="!showTq">
    <div style="position: absolute;color:#fff;top:36%;font-size:18px;left:4%;">心率</div>
    <div style="position: absolute;color:#fff;top:51%;font-size:18px;left:4%;">呼吸</div>
    <div style="position: absolute;color:#fff;top:65%;font-size:18px;left:4%;">动脉血气分析</div>
    <div style="position: absolute;color:#fff;top:81%;font-size:18px;left:4%;">血氧饱和度</div>
  </div>
  <div class="barChart" v-else>
    <div style="position: absolute;color:#fff;top:36%;font-size:28px;left:4%;">心率</div>
    <div style="position: absolute;color:#fff;top:51%;font-size:28px;left:4%;">呼吸</div>
    <div style="position: absolute;color:#fff;top:65%;font-size:28px;left:4%;">动脉血气分析</div>
    <div style="position: absolute;color:#fff;top:81%;font-size:28px;left:4%;">血氧饱和度</div>
  </div>
</template>

<script>
export default {
  name: "",
  data() {
    return {
      echartData: [15, 19, 24, 25, 22, 23, 26, 26, 20, 24, 29, 29],
      showTq:false,
    };
  },
  methods: {
    setChart() {
      var xAxisData = [];
      for (var i = 0; i < 200; i++) {
        xAxisData.push(i);
      }
      var aData = [];
      for (var i = 0; i < 200; i++) {
        let num = Math.random() * (70 - 60) + 60;
        aData.push(num);
      }
      var YData = [];
      for (var i = 0; i < 200; i++) {
        let num = Math.random() * (50 - 40) + 40;
        YData.push(num);
      }
      var zData = [];
      for (var i = 0; i < 200; i++) {
        let num = Math.random() * (30 - 20) + 20;
        zData.push(num);
      }
      var vData = [];
      for (var i = 0; i < 200; i++) {
        let num = Math.random() * (10 - 0) + 0;
        vData.push(num);
      }
      if (window.innerWidth > 2560) {
        var fontSize = 40;
      } else {
        var fontSize = 31;
      }
      let option = {
        tooltip: {
          // 鼠标悬停到图表上时的提示框
        },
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
        yAxis: {
          // 柱状图的纵坐标 (每一个分类的商品数量)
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
        series: [
          // 图表类型和数据 (每一个对象是一个图表)
          {
            name: "ECG信号", // 图表系列名
            type: "line", // 图表类型 line折线图
            data: aData, // 图表数据,
            smooth: true,
            symbol: "none",
            color: "#89D4A2",
          },
          {
            name: "ECG信号1", // 图表系列名
            type: "line", // 图表类型 line折线图
            data: YData, // 图表数据,
            smooth: true,
            symbol: "none",
            color: "#7ECD8A",
          },
          {
            name: "ECG信号2", // 图表系列名
            type: "line", // 图表类型 line折线图
            data: zData, // 图表数据,
            smooth: true,
            symbol: "none",
            color: "#F4598E",
          },
          {
            name: "ECG信号3", // 图表系列名
            type: "line", // 图表类型 line折线图
            data: vData, // 图表数据,
            smooth: true,
            symbol: "none",
            color: "#FFFBE0",
          },
        ],
      };
      console.log(option);
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    resize() {
        if (window.innerWidth > 2560) {
        this.showTq = true
      } else {
        this.showTq = false
      }
      this.myChart.resize();
    },
    changeData(item) {
      if (item == "hospital") {
        this.echartData = [20, 24, 21, 0, 0, 33, 33, 28, 22, 32, 23, 24];
      } else if (item == "home") {
        this.echartData = [15, 19, 24, 25, 22, 23, 26, 26, 20, 24, 29, 29];
      } else if (item == "community") {
        this.echartData = [22, 19, 25, 23, 26, 23, 21, 23, 26, 22, 27, 25];
      }
      this.setChart();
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
  },
  mounted() {
    if (window.innerWidth > 2560) {
        this.showTq = true
      } else {
        this.showTq = false
      }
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
