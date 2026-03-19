<template>
    <div class="barChart"></div>
</template>

<script>
export default {
    name: '',
    data() {
        return {
            echartData:[20, 24, 21,28, 29, 33, 0,0,22,32,23,24]
        }
    },
    methods: {
        setChart() {
            let option = {
                tooltip: {
                    trigger: 'axis',
                    axisPointer: {            // 坐标轴指示器，坐标轴触发有效
                        type: 'shadow'        // 默认为直线，可选为：'line' | 'shadow'
                    },
                    backgroundColor: '#11367a',
                    textStyle: {
                        color: '#6dd0e3',
                        fontSize: 10,
                    },
                },
                legend: {
                    left: "11%",
                    top: "15%",
                    itemWidth: 7,
                    itemHeight: 7,
                    textStyle: {
                        color: '#5CB1C1',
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
                                color: '#122C49'
                            }
                        },
                        axisTick: {show: false},
                        axisLabel: {
                            color: '#61B9C8',
                            fontSize: 10,
                            interval: 0,
                        },
                        data: this.getNearly7Day()
                    }
                ],
                yAxis: [
                    {
                        type: 'value',
                        scale: true,
                        max: 40,
                        min: 0,
                     
                        axisLine: {
                            symbol: ['none', 'arrow'],
                            symbolSize: [6, 6],
                            lineStyle: {
                                color: '#122C49'
                            }
                        },
                        axisLabel: {
                            color: '#61B9C8',
                            showMaxLabel: false,
                            fontSize: 10
                        },
                        splitLine: {
                            show: false,
                        },
                        name: '(mJ/cm²)',
                        nameGap: -5,
                        nameTextStyle: {
                            color: '#63C5DA',
                            fontSize: 13,
                            align: 'right',
                            padding: [30, 4, -20, 0]
                        },
                    }
                ],
                series: [
                    {
                        name: '',
                        type: 'bar',
                        itemStyle: {
                            normal:{
                                    barBorderRadius:[10,10,0,0],
                                    color:{
                                        type: 'linear',
                                        x: 0,
                                        y: 0,
                                        x2: 0,
                                        y2: 1,
                                        colorStops: [{
                                            offset: 0, color: '#50A2F6' // 0% 处的颜色
                                        },
                                            {
                                                offset: 0.4, color: '#9490F9' // 40% 处的颜色
                                            }, {
                                                offset: 1, color: '#DF7DFD' // 100% 处的颜色
                                            }],
                                        global: false // 缺省为 false
                                    } //背景渐变色
                            },
                        },
                        barWidth: 10,
                        barCategoryGap: 10,
                        data:this.echartData,
                        markLine: {
                            silent: true,
                            lineStyle: {
                            normal: {
                                color: '#01fef9'                   // 这儿设置安全基线颜色
                            }
                            },
                            data: [{
                                yAxis: 10
                            }],
                            label: {
                            normal: {
                                formatter: '消毒\n达标线'           // 这儿设置安全基线
                            }
                            },
                        }
                    },
                ]
            };
            console.log(option)
            this.myChart = this.$echarts(this.$el);

            this.myChart.clear();
            this.myChart.resize()
            this.myChart.setOption(option);
        },
        getNearly7Day() {
            let days = []
            var date = new Date()
            for (let i = 0; i <= 24 * 11; i += 24) {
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
        changeData(item){
          if(item=='大厅'){
            this.echartData = [20, 24, 21,28, 29, 33, 0,0,22,32,23,24]
          }else if(item=='玄关'){
            this.echartData = [15, 19, 24,25, 22, 23, 26,26,20,24,29,29]

          }else if(item=='卧室'){
            this.echartData = [22, 19, 25,23, 26, 23, 21,23,26,22,27,25]
            
          }else if(item=='书房'){
            this.echartData = [17, 24, 21,28, 29, 0, 18,19,32,27,29,26]

          }
        //   this.myChart.clear();
          this.setChart()
        }
    },
    mounted() {
        this.setChart()
    },
}
</script>

<style lang="scss" scoped>
.barChart {
    width: 97%;
    height: 90%;
}
</style>