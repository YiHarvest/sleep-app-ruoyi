<template>
    <div class="barChart"></div>
</template>

<script>
export default {
    name: '',
    data() {
        return {
            echartData: [88,90,89,91,87,93,90]
        }
    },
    methods: {
        setChart() {
            if(window.innerWidth>2560){
                    var fontSize = 40
                }else{
                    var fontSize = 31
                }
            let option = {
                title:{//设置图表的标题
                    text:"七日内睡眠效率统计",
                    x:"center",
                    y:'4%',
                    textStyle:{//设置主标题的文字风格
                        color:"#fff",//字体颜色
                        fontSize:fontSize, //文字大小
                    },
                },
                tooltip: {
                    trigger: 'axis',
                    axisPointer: {            // 坐标轴指示器，坐标轴触发有效
                        type: 'shadow'        // 默认为直线，可选为：'line' | 'shadow'
                    },
                    backgroundColor: '#fff',
                    textStyle: {
                        color: '#000',
                        fontSize: 10,
                    },
                },
                legend: {
                    left: "11%",
                    top: "15%",
                    itemWidth: 7,
                    itemHeight: 7,
                    textStyle: {
                        color: '#000',
                        fontSize: 13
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
                                color: '#fff'
                            }
                        },
                        axisTick: { show: false },
                        axisLabel: {
                            color: '#fff',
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
                        max:80,
                        min:100,
                        axisLine: {
                            symbol: ['none', 'arrow'],
                            symbolSize: [6, 6],
                            lineStyle: {
                                color: '#fff'
                            }
                        },
                        axisLabel: {
                            color: '#fff',
                            showMaxLabel: false,
                            fontSize: 15,
                            fontWeight: 600
                        },
                        splitLine: {
                            show: false,
                        },
                        name: '%',
                        nameGap: -5,
                        nameTextStyle: {
                            color: '#fff',
                            fontSize: 14,
                            align: 'right',
                            padding: [0, 5, 0, 0]
                        },
                    }
                ],
                series: [
                    {
                        name: '',
                        type: 'bar',
                        itemStyle: {
                            color:'#fff'
                            // normal:{
                                  
                            //         color: {
                            //             type: 'linear',
                            //             x: 0,
                            //             y: 0,
                            //             x2: 0,
                            //             y2: 1,
                            //             colorStops: [{
                            //                 offset: 0, color: '#fff'// 0% 处的颜色
                            //             },
                            //             {
                            //                 offset: 0.4, color: '#fff' // 40% 处的颜色
                            //             }, {
                            //                 offset: 1, color: '#fff'  // 100% 处的颜色
                            //             }],
                            //             global: false, // 缺省为 false
                            //         }, //背景渐变色
                            // },

                        },
                        barWidth: 10,
                        barCategoryGap: 10,
                        data: this.echartData,
                    },
                ]
            };
            console.log(option)
            this.myChart = this.$echarts(this.$el);

            this.myChart.clear();
            this.myChart.resize()
            this.myChart.setOption(option);
        },
        resize(){
          this.myChart.resize()
        },
        changeData(item) {
            if (item == 'hospital') {
                this.echartData = [20, 24, 21, 0, 0, 33, 33, 28, 22, 32, 23, 24]
            } else if (item == 'home') {
                this.echartData = [15, 19, 24, 25, 22, 23, 26, 26, 20, 24, 29, 29]

            } else if (item == 'community') {
                this.echartData = [22, 19, 25, 23, 26, 23, 21, 23, 26, 22, 27, 25]

            }
            this.setChart()
        },
        getNearly7Day() {
            let days = []
            var date = new Date()
            for (let i = 0; i <= 24 * 6; i += 24) {
                //今天加上前6天
                let dateItem = new Date(date.getTime() - i * 60 * 60 * 1000) //使用当天时间戳减去以前的时间毫秒（小时*分*秒*毫秒）
                let y = dateItem.getFullYear() //获取年份
                let m = dateItem.getMonth() + 1 //获取月份js月份从0开始，需要+1
                let d = dateItem.getDate() //获取日期
                m = this.addDate0(m) //给为单数的月份补零
                d = this.addDate0(d) //给为单数的日期补零
                let valueItem =  m + '/' + d //组合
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
        }
    },
    mounted() {
        this.setChart()
    },
}
</script>

<style lang="scss" scoped>
.barChart {
    width: 100%;
    height: 98%;
}
</style>