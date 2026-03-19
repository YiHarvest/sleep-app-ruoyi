<template>
  <!-- <section class="main-container2" > -->
  <section class="main-container2" @click="jumpDevice1">
    <div class="leftrange">
      <img
        src="~@/assets/home/backhome.png"
        style="cursor: pointer; position: relative; z-index: 999"
        @click="backhome"
      />
      <img
        src="~@/assets/home/back.png"
        style="cursor: pointer; position: relative; z-index: 999"
        @click="history"
      />
    </div>
    <div class="title1">
      <iframe
        scrolling="no"
        src="https://tianqiapi.com/api.php?style=ty&skin=pitaya&fontsize=22&color=fff&city=温州"
        frameborder="0"
        width="100%"
        height="60"
        allowtransparency="true"
        style="    position: absolute;
                    right: 3%;
                    top: 25%;
                    width: 15%;
                    color:#fff
                }"
      ></iframe>
    </div>
    <div
      style="
        width: 100%;
        height: auto;
        display: flex;
        justify-content: center;
        align-items: center;
      "
    >
      <img src="~@/assets/home/headTitle.png" alt="" />
    </div>
    <div class="topNav1">
      <div class="box current">首页</div>
      <div class="box" @click="jumpDevice">国科109展厅</div>
      <!-- <div class="box" @click="jumpBigscreen('大厅')">国科109展厅</div> -->
      <div class="box" @click="jumpBigscreen('415')">国科415会议室</div>
      <div class="box" @click="jumpBigscreen('303')">国科303办公室</div>
    </div>
    <div class="centertj">
      <div class="frame" v-for="(item, index) in deviceInfo" :key="index">
        <div class="toptitle">
          {{ item.title }}
        </div>
        <div class="smalltitle">
          {{ item.subtitles }}
        </div>
        <div class="bottominfo">
          <img
            :src="item.pic"
            style="width: 50%; height: auto"
            v-if="item.subtitles"
          />
          <img
            :src="item.pic"
            style="width: 19%; height: auto; margin-left: 8%; margin-top: -5%"
            v-else
          />
          <div class="rightdiv">
            <div class="num">{{ item.num }}</div>
            <div style="font-size: 2em; color: #4e70a0; margin-left: 15%">
              台
            </div>
          </div>
        </div>
      </div>
    </div>
    <div
      style="
        width: 100%;
        height: 62%;
        display: flex;
        justify-content: center;
        align-items: center;
      "
    >
      <div style="width: 92%; height: 93%" class="backgroundinfo">
        <div style="width: 117%; height: 80%;    display: flex;
         justify-content: center;
         align-items: center;">
          <video
            ref="videoPlayer"
            id="videoPlayer"
            class="video"
            width="80%;"
            style="margin-top:2%"
            autoplay
            loop
            muted
            src="./video1.mp4"
          ></video>
        </div>
      </div>

      <!-- <div style="width:50%;height:100%;padding:2% 2.8% 0 2.8%">
        <div class="leftbox" >
          <video
              ref="videoPlayer"
              id="videoPlayer"
              class="video"
              width="98%;"
              autoplay
              loop
              muted
              src="./video1.mp4"
          ></video>
        </div>
      </div>
      <div style="width:50%;height:100%;padding:2% 4.8% 0 0%;">
        <div class="rightbox" id="rightbox">
          <div class="topbox" style="top:-5%">
              <img
                src="~@/assets/home/devicebottom.png"
                style="height:50%;width:auto"
              />
              <div
                style="color:#fff;font-size:1.8em;margin-left:1.5%;letter-spacing: 2px;"
              >
                实时监控
              </div>
              <img
                src="~@/assets/home/imgxx.png"
                style="margin-top: 2%;
               margin-left: 2%;"
              />
            </div>
            <div style="width:100%;height:20%;margin-top:-6%;overflow: hidden;">
              <div class="videolist" id="videocontainer00" >
              <div id="video5" >
                <div id="video-container0"></div>
              </div>
            </div>
            </div>
            <img
                  src="~@/assets/home/device1.png"
                  style="height:auto;width:95%;margin-top:3%;"
             />
        </div>
      </div> -->
    </div>
    <!-- ------------------- -->
    <!-- ------------------- -->
    <el-dialog title="异常设备信息" :visible.sync="dialogVisible" width="60%">
      <el-table :data="tableData" style="width: 100%">
        <el-table-column prop="a" label="设备名称"> </el-table-column>
        <el-table-column prop="b" label="设备编号"> </el-table-column>
        <el-table-column prop="c" label="设备位置"> </el-table-column>
        <el-table-column prop="d" label="故障"> </el-table-column>
      </el-table>
      <span slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取 消</el-button>
      </span>
    </el-dialog>
  </section>
</template>

<script>
import img1 from "@/assets/home/total.png";
import img2 from "@/assets/home/44444.png";
import img3 from "@/assets/home/55555.png";
import img4 from "@/assets/home/33333.png";
import img5 from "@/assets/home/22222.png";
import barchart from "./echarts/barchart.vue";
import linechart from "./echarts/linechart.vue";
import { getvideotoken } from "@/api/login";
import "./ezuikit.js";
import flvjs from "flv.js";
export default {
  name: "",
  components: {
    barchart,
    linechart,
  },
  data() {
    return {
      theme: "home",
      deviceInfo: [
        { title: "紫外消毒设备总数", subtitles: "", pic: img1, num: 14 },
        {
          title: "上下层空气交替消毒设备",
          subtitles: "神灯",
          pic: img2,
          num: 4,
        },
        {
          title: "上层空气消毒设备",
          subtitles: "逐风",
          pic: img3,
          num: 3,
        },
        {
          title: "上层空气消毒设备",
          subtitles: "哨兵",
          pic: img4,
          num: 2,
        },
        {
          title: "上层空气消毒设备",
          subtitles: "游侠",
          pic: img5,
          num: 5,
        },
      ],
      dialogVisible: false,
      tableData: [
        {
          a: "六面消杀设备",
          b: "6c4c186f573a351b98ialj",
          c: "龙湾区金联路1号国科415办公室",
          d: "上层灯珠未打开",
        },
      ],
      videotoken: "",
    };
  },
  mounted() {
    window.addEventListener("resize", this.resizeHandle);
    // this.getvideotoken();
    setTimeout(() => {
      if (this.$route.path == "/home1" && this.$route.query.auto == "1") {
        this.$router.push("/deviceInfo?auto=1");
      }
    }, 10000);
  },
  beforeDestroy() {
    if (window.player7) {
      window.player7.stop();
      window.player7 = null;
    }
  },
  destroyed() {
    /* 窗口变化时自适应 步骤三 组件被注销时，缩放函数是匿名函数，且仍然在事件监听列表中，
    因此匿名函数和匿名函数中用到的外部变量在组件注销后均不会被清理。
     所以要手动清理 */
    window.removeEventListener("resize", this.resizeHandle);
  },
  methods: {
    jumpBigscreen(item) {
      this.$router.push(`/bigscreen?type=${item}`);
    },
    jumpDevice1() {
      this.$router.push("/deviceInfo");
    },
    // 获取视频token
    getvideotoken() {
      // getvideotoken().then(res=>{
      //   this.videotoken = res.data.data.accessToken
      //   this.videoplay()
      // })
      this.$http
        .post(
          "https://open.ys7.com/api/lapp/token/get?appKey=23279140033f4924a12dd114fe4ce31c&appSecret=4bba4145468cba005fa52425f7b446d7",
          {
            appKey: "23279140033f4924a12dd114fe4ce31c",
            appSecret: "4bba4145468cba005fa52425f7b446d7",
          },
          {
            headers: {
              "content-type": "application/x-www-form-urlencoded",
            },
          }
        )
        .then((res) => {
          this.videotoken = res.data.data.accessToken;
          this.videoplay();
        });
    },
    jumpDevice() {
      this.$router.push("/deviceInfo");
    },
    videoplay() {
      var div = document.getElementById("rightbox");
      if (window.innerWidth > 2560) {
        var h = div.offsetHeight - 150; // 返回元素的总高度
      } else {
        var h = div.offsetHeight - 60; // 返回元素的总高度
      }
      var w = div.offsetWidth - 40; // 返回元素的总宽度
      let jumpTitle;

      jumpTitle = "L22991174";

      var player7 = new EZUIKit.EZUIKitPlayer({
        id: "video-container0", // 视频容器ID
        accessToken: this.videotoken,
        url: `ezopen://open.ys7.com/${jumpTitle}/1.hd.live`,
        template: "9bde5a98ad2d43308028d7e9bede4dca",
        //plugin: ['talk'], // 加载插件，talk-对讲
        width: w,
        height: h,
      });
      window.player7 = player7;
    },
    resizeHandle() {
      // this.$refs.barchart.resize();
      // this.$refs.linchart.resize();
    },
    backhome() {
      this.$router.push("/index");
    },
    history() {
      this.$router.push("/index");
    },
  },
};
</script>
<style>
.header-controls {
  display: none !important;
}
</style>
<style lang="scss" scoped>
* {
  font-family: "思源黑体", Helvetica, "Microsoft YaHei", Arial, sans-serif !important;
}

.leftrange {
  height: 100%;
  position: absolute;
  left: 1%;
  top: 2%;
  color: #75deef;
  font-size: 28px;
}
.videolist {
  height: 120%;
  margin-top: -3%;
  position: relative;
  z-index: 99999;
}
.errbg {
  width: 34%;
  height: 70%;
  background: url("~@/assets/home/successbg.png") no-repeat;
  // background: url('~@/assets/home/errbg.png') no-repeat;
  background-size: 100% 100%;
  cursor: pointer;
}

.current {
  background: url("~@/assets/home/current.png") no-repeat;
  background-size: 100% 100%;
}

.box {
  width: 13%;
  height: 100%;
  font-size: 2em;
  color: #fff;
  letter-spacing: 3px;
  display: flex;
  justify-content: center;
  align-items: center;
  cursor: pointer;
}

.topNav1 {
  width: 100%;
  height: 6%;
  display: flex;
  margin-top: -0.5%;
  justify-content: center;
  align-items: center;
}

.successbg {
  width: 34%;
  height: 70%;
  background: url("~@/assets/home/successbg.png") no-repeat;
  margin-left: 5%;
  background-size: 100% 100%;
}

.main-container2 {
  width: 100%;
  height: 100%;
  font-size: 14px;
  position: relative;

  .staticChart {
    width: 100%;
    height: 76%;
  }

  .centertj {
    width: 100%;
    height: 15%;
    padding: 0 1%;
    margin-top: 0.5%;
    display: flex;

    .frame {
      width: 16%;
      height: 100%;
      background: url("~@/assets/home/commonFrame.png") no-repeat;
      background-size: 100% 100%;
      margin-left: 3.3%;

      .toptitle {
        width: 100%;
        height: 35%;
        font-size: 1.5em;
        color: #cadafe;
        display: flex;
        align-items: center;
        padding-left: 8%;
        font-weight: 700 !important;
        letter-spacing: 1px;
      }

      .smalltitle {
        color: #bfd0f3;
        font-size: 1.5em;
        height: 20%;
        display: flex;
        align-items: center;
        padding-left: 8%;
      }

      .bottominfo {
        width: 100%;
        height: 45%;
        padding-left: 8%;
        display: flex;
        align-items: center;
        position: relative;
      }

      .rightdiv {
        float: right;
        display: flex;
        position: absolute;
        right: 10%;
        align-items: center;

        .num {
          font-size: 4em;
          color: #29dbe1;
          font-weight: 700 !important;
        }
      }
    }
  }

  .topbox {
    width: 100%;
    height: 20%;
    display: flex;
    align-items: center;
    padding-left: 3%;
    margin-top: 0.5%;
    position: relative;
  }

  .statistics {
    width: 100%;
    height: 48%;
    display: flex;
    position: relative;

    .staticFrame {
      width: 100%;
      height: 100%;
      background: url("~@/assets/home/bottomFrame.png") no-repeat;
      background-size: 100% 100%;
      margin-left: 3.3%;
    }
  }

  .disinfection {
    width: 100%;
    height: 48%;
    display: flex;
    margin-top: 2%;

    .disinfectionFrame {
      width: 100%;
      height: 100%;
      background: url("~@/assets/home/bottomFrame.png") no-repeat;
      background-size: 100% 100%;
      margin-left: 3.3%;
    }
    .disinfectionFrame1 {
      width: 44%;
      height: 100%;
      background: url("~@/assets/home/bottomFrame.png") no-repeat;
      background-size: 100% 100%;
      margin-left: 3.3%;
    }
  }
}
.title1 {
  width: 100%;
  height: 11%;
  position: absolute;
}
.rightbox {
  width: 100%;
  height: 99%;
  background: url("~@/assets/home/rightBg.png") no-repeat;
  background-size: 100% 100%;
  position: relative;
  z-index: 9999;
  margin-top: -0.2%;
  display: flex;
  justify-content: center;
  align-items: center;
  flex-direction: column;
}
.backgroundinfo {
  // background: url("~@/assets/home/rightBg.png") no-repeat;
  // background-size: 100% 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  flex-direction: column;
}
.leftbox {
  width: 100%;
  height: 99%;
  background: url("~@/assets/home/rightBg.png") no-repeat;
  background-size: 100% 100%;
  position: relative;
  z-index: 9999;
  margin-left: 3%;
  display: flex;
  justify-content: center;
  align-items: center;
}
#video5 {
  display: flex;
  justify-content: center;
  align-items: center;
}
</style>
