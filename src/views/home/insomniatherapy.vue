<template>
  <section class="sleeptherapy">
    <div class="head" @click="jumpSleep">
      <div class="title11">CBT-I睡眠助手</div>
    </div>
    <div class="containerBtm">
       <div style="width:30%;height:100%;display:flex;align-items: center;flex-direction: column;">
       <div  class="acbox" v-for="(item,index) in menu" :key="index" @click="currentChange(index,item.name)" :class="{current:currentIndex==index}">
         <div style='font-size:2.4em;color:#fff;font-weight:700;position: absolute;left:22%;top:34%;'>{{ index +1 }}</div>
         <div style='font-size:1.8em;color:#fff;font-weight:300;position: absolute;right:13%;bottom:30%;color:#A2BEF0'>{{ item.name }}</div>
      </div>
      </div>
       <div style="width:70%;height:100%;padding:20px 20px 50px 20px">
        <SleepHygieneBookshelf v-if="currentName === '睡眠卫生'" ref="bookshelf"></SleepHygieneBookshelf>
        <RelaxationTraining v-else-if="currentName === '放松训练'" ref="relaxationTraining"></RelaxationTraining>
        <SleepRestriction v-else-if="currentName === '睡眠限制'" ref="sleepRestriction"></SleepRestriction>
        <StimulusControl v-else-if="currentName === '刺激控制'" ref="stimulusControl"></StimulusControl>
        <chat2 v-else-if="currentName !== '认知疗法'" :currentName="currentName" ref="chat2"></chat2>
        <CbtChat v-else ref="cbtChat"></CbtChat>
      </div>
       
    </div>
  </section>
</template>

<script>
import chat2 from "./chat2.vue";
import CbtChat from "./cbtchat.vue";
import SleepHygieneBookshelf from "./sleephygienebookshelf.vue";
import RelaxationTraining from "./RelaxationTraining.vue";
import SleepRestriction from "./SleepRestriction.vue";
import StimulusControl from "./StimulusControl.vue";
export default {
  name: "",
  components: {
    chat2,
    CbtChat,
    SleepHygieneBookshelf,
    RelaxationTraining,
    SleepRestriction,
    StimulusControl
  },
  data() {
    return {
      theme: "home",
      menu:[{name:'睡眠限制'},{name:'刺激控制'},{name:'放松训练'},{name:'睡眠卫生'},{name:'认知疗法'}],
      currentIndex:0,
      currentName:'睡眠限制'
    };
  },
  mounted() {
    window.addEventListener("resize", this.resizeHandleChart);
  },
  destroyed() {
    /* 窗口变化时自适应 步骤三 组件被注销时，缩放函数是匿名函数，且仍然在事件监听列表中，
    因此匿名函数和匿名函数中用到的外部变量在组件注销后均不会被清理。
     所以要手动清理 */
    window.removeEventListener("resize", this.resizeHandleChart);
  },
  methods: {
    resizeHandleChart() {
      
    },
    jumpSleep(){
      this.$router.push('/bedroom1')
    },
    search(){
      this.$refs.centerC.link()
    },
    currentChange(index, name) {
      this.currentIndex = index;
      this.currentName = name;
      // 新增：切换到认知疗法时自动发送“开始”
      if(name === '认知疗法'){
        this.$nextTick(()=>{
          if(this.$refs.cbtChat && this.$refs.cbtChat.sendStartMessage){
            this.$refs.cbtChat.sendStartMessage();
          }
        });
      }
    },
  },
};
</script>

<style lang="scss" scoped>
.sleeptherapy {
  width: 100%;
  height: 100%;
  background: #010f28;
  .head {
    width: 100%;
    height: 143px;
    background: url("~@/assets/home/head.png") no-repeat;
    background-size: cover;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 50px;
    padding-bottom: 50px;
    font-weight: 700;
    .title11 {
      background-image: -webkit-linear-gradient(
        bottom,
        #f9fafe,
        #becbf4,
        #96acec
      );
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
  }
  .containerBtm {
    width: 100%;
    height: calc(100vh - 143px);
    display: flex;
    .leftcontainer {
      width: 32%;
      height: 100%;
      padding: 20px 20px 20px 40px;
      .topDiv {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
      .btmDiv {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
        margin-top: 5%;
      }
    }
    .centercontainer {
      width: 36%;
      height: 100%;
      padding: 20px;
      .centerDiv {
        width: 100%;
        height: 97.7%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
    }
    .rightcontainer {
      width: 32%;
      height: 100%;
      padding: 20px 40px 20px 20px;
      .topDivR {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
      .btmDivR {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
        margin-top: 5%;
      }
    }
  }
  .titleCommon {
    width: 100%;
    height: 80px;
    line-height: 80px;
    color: #fff;
    font-family: "思源黑体" !important;
    font-size: 1.6em;
    padding-left: 20px;
    position: relative;
  }
  .btmDivL {
    width: 100%;
    height: calc(100% - 80px);
  }
}
.acbox{
  width:55%;
  height:16%;
  margin-top:2%;
  position: relative;
  cursor: pointer;
  background: url(../../assets/bedroom/commondk.png) no-repeat;
  background-size: contain ;
  background-position: center center;
}
.current{
  background: url(../../assets/bedroom/active.png) no-repeat;
  background-size: contain ;
  background-position: center center;
}
</style>
<style>
@media screen and (min-width: 2500px) {
  .sleeptherapy {
    zoom: 1.5;
  }
}
div, span, p {
    caret-color: transparent;
}
</style>
