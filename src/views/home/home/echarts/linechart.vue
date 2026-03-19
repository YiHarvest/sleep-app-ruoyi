<template>
  <div class="doubleLine"></div>
</template>

<script>
export default {
  name: "",
  data() {
    return {
      echartData: [68, 86, 142, 176, 152, 167, 178],
      myChart:null
    };
  },
  methods: {
    setChart() {
      let option = {
        tooltip: {
          trigger: "axis",
        },
        legend: {
          right: "5%",
          top: "0%",
          itemWidth: 35,
          itemHeight: 20,
          textStyle: {
            color: "#ffffff",
            fontSize: 18,
          },
        },
        grid: {
          top: "12%",
          left: "10%",
          right: "10%",
          bottom: "14%",
          containLabel: false,
        },

        xAxis: [
          {
            type: 'category',
            boundaryGap: true,
            axisLine: {
              symbol: ['none', 'arrow'],
              symbolSize: [6, 6],
              symbolOffset: [0, 10],
              lineStyle: {
                color: '#00E3FF'
              }
            },
            axisTick: { show: false },
            axisLabel: {
              color: '#C5C6C7',
              fontSize: 15,
              fontWeight: 600,
              interval: 0,
            },
            data: this.getLastSixMon().reverse()
          }
        ],
        yAxis: [
          {
            type: "value",
            scale: true,
            axisLine: {
              symbol: ["none", "arrow"],
              symbolSize: [6, 6],
              lineStyle: {
                color: "#00E3FF",
              },
            },
            axisLabel: {
              color: "#C5C6C7",
              showMaxLabel: false,
              fontSize: 15,
              fontWeight: 600
            },
            name: "(mJ/cm²)",
            nameGap: -10,
            nameTextStyle: {
              color: "#C5C6C7",
              fontSize: 14,
              align: "right",
              padding: [0, -30, 13, 0],
            },
            splitLine: {
              show: false,
            },
          },
        ],
        series: [
          {
            name: '卧室',
            type: 'bar',
            itemStyle: {
              normal: {
                color: {
                  type: 'linear',
                  x: 0,
                  y: 0,
                  x2: 0,
                  y2: 1,
                  colorStops: [{
                    offset: 0, color: '#02719C'// 0% 处的颜色
                  },
                  {
                    offset: 0.4, color: '#02719C' // 40% 处的颜色
                  }, {
                    offset: 1, color: '#02719C'  // 100% 处的颜色
                  }],
                  global: false, // 缺省为 false
                }, //背景渐变色
              },

            },
            barWidth: 17,
            barCategoryGap: 10,
            data: [120, 122, 124, 124, 120,60],
          },
          {
            name: '玄关',
            type: 'bar',
            itemStyle: {
              normal: {
                color: {
                  type: 'linear',
                  x: 0,
                  y: 0,
                  x2: 0,
                  y2: 1,
                  colorStops: [{
                    offset: 0, color: '#035C4C'// 0% 处的颜色
                  },
                  {
                    offset: 0.4, color: '#035C4C' // 40% 处的颜色
                  }, {
                    offset: 1, color: '#035C4C'  // 100% 处的颜色
                  }],
                  global: false, // 缺省为 false
                }, //背景渐变色
              },

            },
            barWidth: 17,
            barCategoryGap: 10,
            data: [112, 121, 121, 132, 110,59],
          },
          {
            name: '大厅',
            type: 'bar',
            itemStyle: {
              normal: {
                color: {
                  type: 'linear',
                  x: 0,
                  y: 0,
                  x2: 0,
                  y2: 1,
                  colorStops: [{
                    offset: 0, color: '#1B529E'// 0% 处的颜色
                  },
                  {
                    offset: 0.4, color: '#1B529E' // 40% 处的颜色
                  }, {
                    offset: 1, color: '#1B529E'  // 100% 处的颜色
                  }],
                  global: false, // 缺省为 false
                }, //背景渐变色
              },

            },
            barWidth: 17,
            barCategoryGap: 10,
            data: [150, 152, 153, 151, 140,60],
          },
          {
            name: '卫生间',
            type: 'bar',
            itemStyle: {
              normal: {
                color: {
                  type: 'linear',
                  x: 0,
                  y: 0,
                  x2: 0,
                  y2: 1,
                  colorStops: [{
                    offset: 0, color: '#3B246D'// 0% 处的颜色
                  },
                  {
                    offset: 0.4, color: '#3B246D' // 40% 处的颜色
                  }, {
                    offset: 1, color: '#3B246D'  // 100% 处的颜色
                  }],
                  global: false, // 缺省为 false
                }, //背景渐变色
              },

            },
            barWidth: 17,
            barCategoryGap: 10,
            data: [90, 95, 94, 93, 80,50],
          },
        ],
      };
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    setChart1() {
      let option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {            // 坐标轴指示器，坐标轴触发有效
            type: 'shadow'        // 默认为直线，可选为：'line' | 'shadow'
          },
          backgroundColor: '#fff',
          textStyle: {
            color: '#ffffff',
            fontSize: 16,
          },
        },
        legend: {
          left: "11%",
          top: "15%",
          itemWidth: 7,
          itemHeight: 7,
          textStyle: {
            color: '#ffffff',
            fontSize: 16
          }
        },
        grid: {
          top: '12%',
          bottom: '12%',
          left: "10%",
          right: '10%',
          containLabel: false
        },
        xAxis: [
          {
            type: 'category',
            boundaryGap: true,
            axisLine: {
              symbol: ['none', 'arrow'],
              symbolSize: [6, 6],
              symbolOffset: [0, 10],
              lineStyle: {
                color: '#ffffff'
              }
            },
            axisTick: { show: false },
            axisLabel: {
              color: '#ffffff',
              fontSize: 15,
              fontWeight: 600,
              interval: 0,
            },
            data: this.getNearly7Day()
          }
        ],
        yAxis: [
          {
            type: 'value',
            scale: true,
            max: 100,
            min: 0,
            axisLine: {
              symbol: ['none', 'arrow'],
              symbolSize: [6, 6],
              lineStyle: {
                color: '#ffffff'
              }
            },
            axisLabel: {
              color: '#ffffff',
              showMaxLabel: false,
              fontSize: 15,
              fontWeight: 600
            },
            splitLine: {
              show: false,
            },
            name: '',
            nameGap: -5,
            nameTextStyle: {
              color: '#ffffff',
              fontSize: 16,
              align: 'right',
              padding: [100, 37, 0, 0]
            },
          }
        ],
        series: [
          {
            name: '',
            type: 'bar',
            itemStyle: {
              normal: {
                barBorderRadius: [10, 10, 0, 0],
                color: {
                  type: 'linear',
                  x: 0,
                  y: 0,
                  x2: 0,
                  y2: 1,
                  colorStops: [{
                    offset: 0, color: '#39B1A9'// 0% 处的颜色
                  },
                  {
                    offset: 0.4, color: '#62B992' // 40% 处的颜色
                  }, {
                    offset: 1, color: '#88C07E'  // 100% 处的颜色
                  }],
                  global: false, // 缺省为 false
                }, //背景渐变色
              },
            },
            barWidth: 10,
            barCategoryGap: 10,
            data: this.echartData,
          },
        ]
      };
      let myChart = this.$echarts(this.$el);

      myChart.clear();
      myChart.resize();
      myChart.setOption(option);
    },
    resize(){
          this.myChart.resize()
        },
    getNearly7Day() {
      let days = []
      var date = new Date()
      for (let i = 0; i <= 24 * 8; i += 24) {
        //今天加上前6天
        let dateItem = new Date(date.getTime() - i * 60 * 60 * 1000) //使用当天时间戳减去以前的时间毫秒（小时*分*秒*毫秒）
        let y = dateItem.getFullYear() //获取年份
        let m = dateItem.getMonth() + 1 //获取月份js月份从0开始，需要+1
        let d = dateItem.getDate() //获取日期
        m = this.addDate0(m) //给为单数的月份补零
        d = this.addDate0(d) //给为单数的日期补零
        let valueItem = m + '/' + d //组合
        days.push(valueItem) //添加至数组
      }
      return days.reverse()
    },
    getNearly5Day() {
      let days = []
      var date = new Date()
      for (let i = 0; i <= 24 * 5; i += 24) {
        //今天加上前6天
        let dateItem = new Date(date.getTime() - i * 60 * 60 * 1000) //使用当天时间戳减去以前的时间毫秒（小时*分*秒*毫秒）
        let y = dateItem.getFullYear() //获取年份
        let m = dateItem.getMonth() + 1 //获取月份js月份从0开始，需要+1
        let d = dateItem.getDate() //获取日期
        m = this.addDate0(m) //给为单数的月份补零
        d = this.addDate0(d) //给为单数的日期补零
        let valueItem = m + '/' + d //组合
        days.push(valueItem) //添加至数组
      }
      return days.reverse()
    },
    //给日期加0
    addDate0(time) {
      if (time.toString().length == 1) {
        time = '0' + time.toString()
      }
      return time
    },
    setChart2() {
      let option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {            // 坐标轴指示器，坐标轴触发有效
            type: 'shadow'        // 默认为直线，可选为：'line' | 'shadow'
          },
          backgroundColor: '#fff',
          textStyle: {
            color: '#ffffff',
            fontSize: 16,
          },
        },
        legend: {
          left: "11%",
          top: "15%",
          itemWidth: 7,
          itemHeight: 7,
          textStyle: {
            color: '#ffffff',
            fontSize: 16
          }
        },
        grid: {
          top: '30%',
          bottom: '12%',
          left: "10%",
          right: '10%',
          containLabel: false
        },
        xAxis: [
          {
            type: 'category',
            boundaryGap: true,
            axisLine: {
              symbol: ['none', 'arrow'],
              symbolSize: [6, 6],
              symbolOffset: [0, 10],
              lineStyle: {
                color: '#ffffff'
              }
            },
            axisTick: { show: false },
            axisLabel: {
              color: '#ffffff',
              fontSize: 15,
              interval: 0,
              fontWeight: 600,
            },
            data: ["4/4", "4/5", "4/6", "4/7", "4/8", "4/9", "4/10", "4/11", "4/12", "4/13"]
            // data: ["6月", "7月", "8月", "9月", "10月", "11月", "12月", "1月", "2月", "3月"]
          }
        ],
        yAxis: [
          {
            type: 'value',
            scale: true,

            axisLine: {
              symbol: ['none', 'arrow'],
              symbolSize: [6, 6],
              lineStyle: {
                color: '#ffffff'
              }
            },
            axisLabel: {
              color: '#ffffff',
              showMaxLabel: false,
              fontSize: 15,
              fontWeight: 600
            },
            splitLine: {
              show: false,
            },
            name: '(%)',
            nameTextStyle: {
              color: '#ffffff',
              fontSize: 18,
              align: 'right',
              padding: [0, 0, 0, 50]
            },
          }
        ],
        series: [
          {
            name: '',
            type: 'bar',
            itemStyle: {
              normal: {
                barBorderRadius: [10, 10, 0, 0],
                color: {
                  type: 'linear',
                  x: 0,
                  y: 0,
                  x2: 0,
                  y2: 1,
                  colorStops: [{
                    offset: 0, color: '#4784FC'// 0% 处的颜色
                  },
                  {
                    offset: 0.4, color: '#F156FD' // 40% 处的颜色
                  }, {
                    offset: 1, color: '#F84DFC'  // 100% 处的颜色
                  }],
                  global: false, // 缺省为 false
                }, //背景渐变色
              },
            },
            barWidth: 10,
            barCategoryGap: 10,
            data: this.echartData,
          },
        ]
      };
      let myChart = this.$echarts(this.$el);

      myChart.clear();
      myChart.resize();
      myChart.setOption(option);
    },
    changeData(item) {
      if (item == 'hospital') {

        this.echartData = [0.75, 0.83, 0.63, 0.9, 0.6, 0.86, 0.77, 0.88, 0.9, 0.75]
        this.setChart2()

      } else if (item == 'home') {
        this.echartData = [68, 86, 142, 176, 152, 167, 178]
        this.setChart()

      } else if (item == 'community') {
        this.echartData = [35, 32, 30, 29, 40, 38, 39, 35, 34, 32]
        this.setChart1()

      } else if (item == 'school') {
        this.echartData = [95, 96, 97, 98, 97, 100, 99, 98, 99, 100]
        this.setChart2()
      }
    },
    getLastSixMon() {var data = new Date();//获取年
      var year = data.getFullYear();//获取月
      var mon = data.getMonth() + 1;
      var arry = new Array();
      for (var i = 0; i < 6; i++) {if (mon <= 0) {year = year - 1;mon = mon + 12;}
      var mon2 = mon;
      if (mon < 10) {
        mon = "0" + mon;
      }
      if (i == 0){
        arry[i] = mon2 + '月'}
       else {arry[i] = mon2 + '月'}mon = mon - 1;}
       return arry;
},
  },
  mounted() {
    console.log( this.getLastSixMon())
    this.getLastSixMon()
    this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.doubleLine {
  height: 100%;
  width: 96%;
}
</style>
