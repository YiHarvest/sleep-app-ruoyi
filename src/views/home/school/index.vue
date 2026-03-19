<template>
  <section class="main-container1" >
     <div class="titlebox">
      <img src="~@/assets/school/title.png" style="height:auto;width:35%;">
      <iframe
        scrolling="no"
        src="https://tianqiapi.com/api.php?style=ty&skin=pitaya&fontsize=22&color=fff&city=温州"
        frameborder="0"
        width="100%"
        height="60"
        allowtransparency="true"
        style="    position: absolute;
                    right: 3%;
                    top: 30%;
                    width: 15%;
                    color:#fff
                }"
      ></iframe>
      <div class="leftrange">
          <img src="~@/assets/home/backhome.png" style="cursor:pointer;position:relative;z-index:999;width:9.1%;height:auto" @click="backhome">
          <img src="~@/assets/home/back.png" style="cursor:pointer;position:relative;z-index:999;width:9.5%;height:auto" @click="history">
        </div>
     </div>
     <div class="bottomBox" v-if="currentIndex==0">
       <div style="width:100%;height:100%;display:flex;">
        <!---------------- 日常行为统计 -------------------------------->
        <div class="leftcontainer">
           <img src="~@/assets/school/lefttitle.png" style="width:90%;height:auto;margin-top:3%;margin-left:4%;">
           <img src="~@/assets/school/tjtitle.png" style="width:30%;height:auto;margin-top:1%;margin-left:4%;">
           <div style="width:100%;height:42%;">
            <div style="width:100%;height:70%;display: flex;">
              <div style="width:33%;height:60%;margin-left:10%;padding-top: 5%;">
                <img src="~@/assets/school/circle.png" style="width:100%;height:auto">
                <div style="font-size:calc(100vw*24/1920);color:#fff;margin-top:-63%;text-align: center;">2398人</div>
              </div>
              <div style="width:60%;height:60%;">
                <img src="~@/assets/school/lineText.png" style="width:85%;height:auto;margin:7% 0 0 -14%;">
                <div  class="boxinfo1">
                  <div style="font-size:calc(100vw*21/1920);color:#fff;font-weight:100 !important">学生人数</div>
                  <div style="font-size:calc(100vw*18/1920);color:#26A8D3;font-weight:100 !important">2190人</div>
                </div>
                <div  class="boxinfo2">
                  <div style="font-size:calc(100vw*21/1920);color:#fff;font-weight:100 !important">教师人数</div>
                  <div style="font-size:calc(100vw*18/1920);color:#26A8D3;font-weight:100 !important">190人</div>
                </div>
                <div  class="boxinfo2">
                  <div style="font-size:calc(100vw*21/1920);color:#fff;font-weight:100 !important">其他人员</div>
                  <div style="font-size:calc(100vw*18/1920);color:#26A8D3;font-weight:100 !important">9人</div>
                </div>
              </div>
            </div>
             <div style="width:100%;height:26%;display:flex">
              <div style="width:50%;height:100%;display: flex;flex-direction: column;justify-content: center;align-items: center;margin-top:1%;">
                <div style="font-size:calc(100vw*22/1920);color:#fff">未到校学生人数</div>
                <div class="bottombox">
                 <div class="commonNum">3</div>
                 <div  class="commonNum">4</div>
                </div>
              </div>
              <div style="width:50%;height:100%;display: flex;flex-direction: column;justify-content: center;align-items: center;margin-top:1%;">
                <div style="font-size:calc(100vw*22/1920);color:#fff">请假人数</div>
                <div style="display:flex;margin-left:-20%">
                  <div style="background:#1A3847;color:#ECA13A;font-size:calc(100vw*32/1920);padding:0 27%;margin-left:10%;border-radius: 4px;">1</div>
                  <div style="background:#1A3847;color:#ECA13A;font-size:calc(100vw*32/1920);padding:0 27%;margin-left:10%;border-radius: 4px;">8</div>
               
                </div>
              </div>
            </div>
           </div>
         <!------------------------------------------------>
           <img src="~@/assets/school/lefttitle2.png" style="width:42%;height:auto;margin-left:4%;">
           <div style="width:100%;height:42%;position: relative;">
          <!---------------- 人员分布占比统计图 -------------------------------->
          <img src="~@/assets/school/echarts.png" style="width:55%;height:auto;margin-left:20%;margin-top:2%;">
          <img src="~@/assets/school/hyl.png" style="width:15%;height:auto;margin-left:10%;position: absolute;bottom:13%;left:0">
          <img src="~@/assets/school/xxl.png" style="width:15%;height:auto;margin-left:10%;position: absolute;bottom:13%;left:25%">
          
          <!------------------------------------------------>
          </div>
        </div>

        <div class="centercontainer">
       <!---------------- 中间 -------------------------------->
          <img src="~@/assets/school/school.png" style="width:90%;height:auto;margin-top:5%;margin-left:5%;">
          <div style="width:100%;height:36%;display:flex;justify-content: center;margin-top:10%;">
            <div class="infobox" v-for="(item,index) in bottomArr" :key="index" @click="jump(item,index)">
              <img src="~@/assets/school/gl3.png" style='width:100%;height:auto;margin-top:50%;' v-if="index==currentIndex">
              <img src="~@/assets/school/gl.png" style='width:100%;height:auto;margin-top:50%;' v-else>
              <div style="color:#fff;font-size:calc(100vw*26/1920);text-align: center;margin-top:-55%;">{{item.name}}</div>
            </div>
          </div>
       <!----------------------------------------------->
        </div>
      <!---------------- 设备统计情况 -------------------------------->
        <div class="rightcontainer">
          <img src="~@/assets/school/righttitle.png" style="width:90%;height:auto;margin-top:3%;margin-left:4%;">
          <img src="~@/assets/school/xstj.png" style="width:38%;height:auto;margin-top:1%;margin-left:4%;">
          <div class="staticBox">
            <lineChart  ref="linchart"></lineChart>
          </div>
          <img src="~@/assets/school/devicestatus.png" style="width:20%;height:auto;margin-top:1%;margin-left:4%;">
          <div style="width:100%;height:29%;display:flex;align-items: center;justify-content: center;">
            <img src="~@/assets/school/status1.png" style="width:42%;height:auto;">
            <img src="~@/assets/school/status2.png" style="width:42%;height:auto;margin-left:2%;">

          </div>
          <img src="~@/assets/school/spjk.png" style="width:20%;height:auto;margin-top:1%;margin-left:4%;">
          <div style="width:100%;height:22%;display:flex;align-items: center;justify-content: center;">
            <img src="~@/assets/school/video1.png" style="width:42%;height:auto;">
            <img src="~@/assets/school/video2.png" style="width:42%;height:auto;margin-left:2%;">
          </div>
        </div>
      <!------------------------------------------------>
      </div>
     </div>
     <div class="ejbox" v-if="currentIndex!=0"> 
        <div class="leftbox">
           <div class="threebox" v-for="(item,index) in leftinfo" :key="index">
             <div style="width:100%;height:30%;display: flex;justify-content: center;align-items: center;">
              <img src="~@/assets/school/iconSmall.png" >
            </div>
            <div style="display:flex;justify-content: center;align-items: center;font-size:1.8em;color:#fff;font-weight: 700;">{{item.name}}</div>
            <div style="display:flex;justify-content: center;align-items: center;">
              <img src="~@/assets/school/line1.png" style="width:80%;margin-top:2%;">
            </div>
            <div style="display:flex;justify-content: center;align-items: center;font-size:1.6em;color:#fff;font-weight: 700;margin-top:2%">签到人数:{{item.num}}人</div>
            <div style="display:flex;justify-content: center;align-items: center;">
              <img src="~@/assets/school/line1.png" style="width:80%;margin-top:2%;">
            </div>
            <div style="display:flex;justify-content: center;align-items: center;font-size:1.6em;color:#fff;font-weight: 700;margin-top:2%">教室环境:已消毒</div>
          </div>
        </div>
        <div class="rightbox">
          <div style="width:100%;height:10%;display:flex;justify-content: center;align-items: center;color:#fff;font-size:3em">视频监控区</div>
          <el-carousel :interval="400000" type="card" height="400px" style="margin-top:4%;">
            <el-carousel-item v-for="(item,index) in videoArr" :key="index">
              <h3 class="medium" >{{ item.value }}</h3>
            </el-carousel-item>
          </el-carousel>
        </div>
     </div>
     <div style="width:100%;height:36%;display:flex;justify-content: center;margin-top:-3.5%;"  v-if="currentIndex!=0">
            <div class="infobox" v-for="(item,index) in bottomArr" :key="index" @click="jump(item,index)">
              <img src="~@/assets/school/gl3.png" style='width:100%;height:auto;margin-top:50%;' v-if="index==currentIndex">
              <img src="~@/assets/school/gl.png" style='width:100%;height:auto;margin-top:50%;' v-else>
              <div style="color:#fff;font-size:calc(100vw*26/1920);text-align: center;margin-top:-55%;">{{item.name}}</div>
            </div>
      </div>
  </section>
</template>

<script>
import lineChart from './echarts/linechart.vue'
export default {
  name: "",
  components: {
    lineChart
  },
  data() {
    return {
      theme: 'school',
      bottomArr:[{name:'主页'},{name:'教学楼'},{name:'多媒体'},{name:'食堂'}],
      currentIndex:0,
      leftinfo:[{name:'一年级1班',num:45},{name:'一年级2班',num:44},{name:'一年级3班',num:46},{name:'二年级1班',num:44},{name:'二年级2班',num:45},
      {name:'二年级3班',num:40},{name:'三年级1班',num:45},{name:'三年级2班',num:44},{name:'三年级3班',num:44}],
      videoArr:[{value:'暂无视频资源'},{value:'暂无视频资源'},{value:'暂无视频资源'},{value:'暂无视频资源'},{value:'暂无视频资源'},{value:'暂无视频资源'}]

    };
  },
  mounted() {
    window.addEventListener('resize', this.resizeHandle1)
    setTimeout(()=>{
      if(this.$route.path=='/school'&&this.$route.query.auto=='1'){
         this.$router.push('/index?path=school')
      }
    },10000)
   },
   destroyed () {
    /* 窗口变化时自适应 步骤三 组件被注销时，缩放函数是匿名函数，且仍然在事件监听列表中，
    因此匿名函数和匿名函数中用到的外部变量在组件注销后均不会被清理。
     所以要手动清理 */
    window.removeEventListener('resize', this.resizeHandle1)
  },
  methods: {
    backhome(){
      this.$router.push('/index')
    },
    resizeHandle(){
      this.$refs.linchart.resize()
    },
    history(){
      this.$router.push('/index')
    },
    jump(v,i){
      this.currentIndex = i
    }
  },
};
</script>

<style lang="scss" scoped>
* {
  font-family: "思源黑体" !important;
}
.main-container1{
  width:100%;
  height:100%;
  background: url('~@/assets/school/bg.png') no-repeat;
  background-size: 100% 100%;
  overflow: hidden;
  .titlebox{
    width:100%;
    height:9%;
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
  }
}
.leftrange {
  height: 100%;
  width:100%;
  position: absolute;
  left: 2%;
  top: 34%;
  color: #75deef;
  font-size: 28px;
}
.bottomBox{
  width:100%;
  height:88%;
  margin-top:.5%;
  padding:2% 3%;
  .leftcontainer{
    width:31%;
    height:100%;
    background: url('~@/assets/school/leftcontainer.png') no-repeat;
     background-size: 100% 100%;
  }
  .centercontainer{
    width:38%;
    height:100%;
    position: relative;
  }
  .rightcontainer{
    width:31%;
    height:100%;
    background: url('~@/assets/school/rightcontainer.png') no-repeat;
     background-size: 100% 100%;
  }
  .infobox{
    width:20%;
    height:100%;
    cursor: pointer;
  }
  .boxinfo1{
    width:65%;height:34%;background:url('~@/assets/school/juxing.png')no-repeat;margin:-10% 0 0 20%;
    background-size:100% 100%;
    display:flex;
    align-items: center;
    justify-content:space-between;
    padding:0 6%;
  }
  .boxinfo2{
    width:65%;height:34%;background:url('~@/assets/school/juxing.png')no-repeat;margin:2% 0 0 20%;
    background-size:100% 100%;
    display:flex;
    align-items: center;
    justify-content: space-between;
    padding:0 6%;
  }
  .bottombox{
    display: flex;
    margin-left:-20%;
  }
  .commonNum{
    background:#1A3847;color:#ECA13A;font-size:calc(100vw*32/1920);padding:0 27%;margin-left:10%;border-radius: 4px;
  }
  .staticBox{
    width:100%;
    height:24%;
  }
}
.ejbox{
  width:100%;
  height:75%;
  padding:2% 4% 0 4%;
  display: flex;
  position: relative;
  font-size:12px;
  .leftbox{
    width:49%;
    height:100%;
    background: rgba(126,206,244,.1);
    border-radius: 3%;
    padding:1% 0;
    overflow-y: scroll;
    .threebox{
      width:30%;
      height:34%;
      background: url('~@/assets/school/commonBg.png') no-repeat;
      background-size:100% 100%;
      margin-left:2%;
      display: inline-block;
      cursor: pointer;
      padding-top:2.5%;
    }
    .threebox:hover{
      background: url('~@/assets/school/activeBg.png') no-repeat !important;
      background-size:100% 100% !important;
    }
  }
  .rightbox{
    width:49%;
    height:100%;
    background: rgba(126,206,244,.1);
    border-radius: 3%;
    margin-left:3%;
    padding:0 2%;
  }
}
.infobox{
    cursor: pointer;
  }
  .el-carousel__item h3 {
    color: #475669;
    font-size: 2.5em;
    opacity: 0.75;
    line-height: 400px;
    display: flex;
    justify-content: center;
  }
  
  .el-carousel__item:nth-child(2n) {
    background-color: #99a9bf;
  }
  
  .el-carousel__item:nth-child(2n+1) {
    background-color: #d3dce6;
  }
</style>
