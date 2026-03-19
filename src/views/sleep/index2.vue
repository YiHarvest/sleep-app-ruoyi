<template>
  <section class="container11">
    <div class="leftrange">
      <img
        src="~@/assets/home/backhome.png"
        style="cursor: pointer; position: relative; z-index: 999"
        @click="backhome"
        v-if="$route.query.back == '1'"
      />
    </div>
    <div class="header">
      <img
        src="~@/assets/school/schooltitle.png"
        style="
          position: relative;
          z-index: 99;
          width: 100%;
          height: auto;
        "
      />
    </div>
    <div class="centercontainer">
      <div class="leftbox">
        <chat :type="schoolType" ref="chat"></chat>
      </div>
      <div class="rightbox">
        <div class="topbox">
          <img
            src="~@/assets/bedroom/rightschool.png"
            style="width: 88%; height: auto"
          />
        </div>
        <div class="bottombox">
          <img
            src="~@/assets/bedroom/smalltitle.png"
            style="width: 60%; height: auto; margin-top: 3%; margin-left: 3%"
          />
          <div
            style="
              width: 100%;
              display: flex;
              height: 18%;
              align-items: center;
              padding-left: 3%;
            "
            v-for="(item, index) in tableData"
            :key="index"
          >
            <img src="~@/assets/bedroom/dian.png" />
            <span style="font-size: 18px; color: #fff">{{ item }}</span>
          </div>
        </div>
      </div>
    </div>
    <div class="bottomcontainer">
      <div class="bottomLeft">
        <div
          style="
            width: 100%;
            height: 30%;
            display: flex;
            justify-content: center;
            align-items: center;
          "
        >
          <img
            src="~@/assets/bedroom/kecheng.png"
            style="width: 32%; height: auto"
          />
        </div>
        <div
          style="
            width: 100%;
            height: 60%;
            display: flex;
            justify-content: center;
            align-items: center;
          "
        >
          <img
            src="~@/assets/bedroom/00.png"
            style="width: 18%; height: auto"
          />
          <img
            src="~@/assets/bedroom/11.png"
            style="width: 18%; height: auto; margin-left: 4%"
          />
          <img
            src="~@/assets/bedroom/22.png"
            style="width: 18%; height: auto; margin-left: 4%"
          />
        </div>
      </div>
      <div class="bottomcenter">
        <div
          style="
            width: 100%;
            height: 30%;
            display: flex;
            justify-content: center;
            align-items: center;
          "
        >
          <img
            src="~@/assets/bedroom/daoshi.png"
            style="width: 32%; height: auto"
          />
        </div>
        <div
          style="width:100%;height:60%;display:flex;justify-content: center;align-items: center;    flex-direction: column;
}"
        >
          <div style="width: 65%; height: 50%; position: relative">
            <img
              src="~@/assets/bedroom/chuzhong.png"
              style="width: 100%; height: auto"
            />
            <img
              src="~@/assets/bedroom/qsk.png"
              style="width: 17%; height: auto;position: absolute;right:5%;top:25%;cursor: pointer;"
              v-if="schoolType=='高中'"
              @click="changeSchoolType('初中')"
            />
          </div>
          <div
            style="width: 65%; height: 50%; margin-top: 2%; position: relative"
          >
            <img
              src="~@/assets/bedroom/gaozhong.png"
              style="width: 100%; height: auto; margin-top: 1%"
    
            />
            <img
              src="~@/assets/bedroom/qsk.png"
              style="width: 17%; height: auto;position: absolute;right:5%;top:30%;cursor: pointer;"
              v-if="schoolType=='初中'"
              @click="changeSchoolType('高中')"
            />
          </div>
        </div>
      </div>
      <div class="bottomright">
        <div
          style="
            width: 100%;
            height: 30%;
            display: flex;
            justify-content: center;
            align-items: center;
          "
        >
          <img
            src="~@/assets/bedroom/gongong.png"
            style="width: 32%; height: auto"
          />
        </div>
        <div
          style="
            width: 100%;
            height: 60%;
            display: flex;
            justify-content: center;
            align-items: center;
          "
        >
          <img
            src="~@/assets/bedroom/keji.png"
            style="width: 16%; height: auto"
          />
          <img
            src="~@/assets/bedroom/ketang.png"
            style="width: 16%; height: auto; margin-left: 16%"
          />
        </div>
      </div>
    </div>
  </section>
</template>

<script>
import chat from "./chat.vue";
import Speech from "speak-tts";
export default {
  name: "",
  data() {
    return {
      tableData: [
        "复习第一章所学梳理重难点，易错点；",
        "系统总结我们身边的学习物质，夯实知识要点；",
        "复习第一章所学梳理重难点，易错点；",
      ],
      schoolType:'高中'
    };
  },
  components: {
    chat,
  },
  watch: {},
  mounted() {},
  beforeDestroy() {},
  methods: {
    backhome() {
      this.$router.push("/index");
    },
    changeSchoolType(row){
      this.schoolType = row
      this.$refs.chat.getHistory(this.schoolType)
    }
  },
};
</script>

<style lang="scss" scoped>
* {
  font-family: "思源黑体" !important;
}
.container11 {
  width: 100%;
  height: 100%;
  background: url("~@/assets/bedroom/bedroomBgc.png") no-repeat;
  background-size: 100% 100%;
  overflow: hidden;
  position: relative;
  .header {
    width: 100%;
    height: 11%;
    position: relative;
  }
  .centercontainer {
    width: 100%;
    height: 60%;
    margin-top: 1%;
    display: flex;
    .leftbox {
      height: 100%;
      width: 75%;
      border: 1px solid #36a0da;
      margin-left: 1%;
      background: rgba(27, 77, 131, 0.5);
    }
    .rightbox {
      width: 22%;
      height: 100%;
      margin-left: 1%;
      .topbox {
        width: 100%;
        height: 49%;
        background: url("~@/assets/school/righttop.png") no-repeat;
        background-size: 100% 100%;
        margin-top: -1.4%;
        display: flex;
        justify-content: center;
        align-items: center;
      }
      .bottombox {
        width: 100%;
        height: 49%;
        background: url("~@/assets/school/rightbottom.png") no-repeat;
        margin-top: 4.6%;
        background-size: 100% 100%;
      }
    }
  }
  .bottomcontainer {
    width: 100%;
    height: 23%;
    margin-top: 1%;
    padding: 0 1%;
    display: flex;
    .bottomLeft {
      width: 32.5%;
      height: 100%;
      background: rgba(248, 248, 248, 0.2);
    }
    .bottomcenter {
      margin-left: 1%;
      width: 32.5%;
      height: 100%;
      background: rgba(248, 248, 248, 0.2);
    }
    .bottomright {
      margin-left: 1%;
      width: 33%;
      height: 100%;
      background: rgba(248, 248, 248, 0.2);
    }
  }
}
.leftrange {
  height: 100%;
  position: absolute;
  left: 1%;
  top: 2%;
  color: #75deef;
  font-size: 28px;
}
</style>
