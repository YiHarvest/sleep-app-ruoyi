<template>
  <div class="barChart"></div>
</template>

<script>
import "echarts-liquidfill";
export default {
  name: "",
  data() {
    return {
      echartData: [10, 11, 12, 10, 11, 12, 12, 10, 11, 13, 10, 9],
    };
  },
  methods: {
    setChart(value) {
      let option = {
        backgroundColor: "transparent",
        series: [
          {
            type: "liquidFill",
            radius: "80%",
            center: ["50%", "55%"],
            color: [
              {
                type: "linear",
                x: 0,
                y: 0,
                x2: 0,
                y2: 1,
                colorStops: [
                  {
                    offset: 0,
                    color: "#36AFC7",
                  },
                  {
                    offset: 1,
                    color: "#36AFC7",
                  },
                ],
                globalCoord: false,
              },
            ],
            data: [value], // data个数代表波浪数
            backgroundStyle: {
              borderWidth: 1,
              color: "RGBA(21, 79, 131, 0.7)",
            },
            label: {
              normal: {
                textStyle: {
                  fontSize: 30,
                  color: "#fff",
                },
                formatter: function (param) {
                    let aaa 
                  if (param.value == 0) {
                     aaa = 0;
                  } else {
                     aaa = (param.value * 600).toFixed(1);
                  }
                  return aaa;
                },
              },
            },
            outline: {
              // show: false
              borderDistance: 0,
              itemStyle: {
                borderWidth: 2,
                borderColor: "#38B5E1",
              },
            },
          },
        ],
      };

      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    getNearly7Day() {
      let days = [];
      var date = new Date();
      for (let i = 0; i <= 24 * 6; i += 24) {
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
    // this.setChart()
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 100%;
  height: 90%;
}
</style>
