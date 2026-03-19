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
      <!-- <img
        src="~@/assets/school/schooltitle.png"
        style="position: relative; z-index: 99; width: 100%; height: auto"
      /> -->
      <div
        style="
          font-size: 65px;
          color: transparent;
          background: linear-gradient(to bottom, #ffffff 0%,#beccf4 50%, #98aded 100%);
          -webkit-background-clip: text;
          background-clip: text;
          margin-top:-3%;
        "
      >
        AI培优课堂
      </div>
    </div>
    <div class="centercontainer">
      <div class="leftbox">
        <chat :type="value" :classChoise="value1" ref="chat"></chat>
      </div>
      <div class="rightbox">
        <div
          style="
            margin-left: 0.5%;
            width: 100%;
            height: 6%;
            border: 1px solid #4598ce;
            display: flex;
          "
        >
          <div
            style="
              width: 49%;
              height: 100%;
              position: relative;
              z-index: 9999;
              display: flex;
              justify-content: center;
              align-items: center;
            "
          >
            <el-select
              v-model="value"
              placeholder="请选择"
              popper-class="select-theme"
              @change="changeTheme"
              :popper-append-to-body="false"
            >
              <el-option
                v-for="item in options"
                :key="item.value"
                :label="item.label"
                :value="item.value"
              >
              </el-option>
            </el-select>
          </div>
          <div
            style="
              width: 49%;
              height: 100%;
              margin-left: 2%;
              position: relative;
              z-index: 9999;
              display: flex;
              justify-content: center;
              align-items: center;
            "
          >
            <el-select
              v-model="value1"
              placeholder="请选择课程"
              popper-class="select-theme"
              :popper-append-to-body="false"
              @change="changeHistory"
            >
              <el-option
                v-for="item in options1"
                :key="item.value"
                :label="item.label"
                :value="item.value"
              >
              </el-option>
            </el-select>
          </div>
        </div>
        <div class="topbox">
          <div
            style="
              width: 90%;
              height: 80%;
              display: flex;
              justify-content: center;
              align-items: center;
              overflow: hidden;
              margin-top: 2%;
            "
          >
            <video
              ref="videoPlayer"
              id="videoPlayer"
              class="video"
              width="100%;"
              autoplay
              loop
              muted
              src="../videoplay.mp4"
            ></video>
          </div>
        </div>
        <div class="bottombox">
          <img
            src="~@/assets/bedroom/selecticon.png"
            style="width: 8%; height: auto; margin-top: 3%; margin-left: 3%"
          />
          <div style="position:absolute;left:14%;top:0;font-size:22px;top:2.5%;letter-spacing: 3px;
              word-spacing: 10px;">操作指南</div>
          <div style="font-size: 19px; padding: 0 3%">
            <div>右上角可以选择切换初中/高中课程进行学习</div>
            <div>AI教程支持以下命令：</div>
            <div>/test：要求测试来评估你的知识和理解能力。</div>
            <div>/config：更新你的AI导师配置/偏好。</div>
            <div>/plan：根据您的偏好创建课程计划。</div>
            <div>/start：开始上课计划。</div>
            <div>/continue：如果输出被剪切，则继续输出。</div>
            <div>/language：更改AI教程语言</div>
            <!-- <div>你也可以说 "/start [工具名称]" 来使用特定的工具开始课程计划。</div> -->
            <div style="position: absolute; right: 5%; bottom: 7%">
              版本号:v1.0.0
            </div>
            <div style="position: absolute; left: 5%; bottom: 7%">
              国科温州研究院
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script>
import chat from "./chat.vue";
import Speech from "speak-tts";
import screenfull from "screenfull";
export default {
  name: "",
  data() {
    return {
      schoolType: "高中",
      options: [
        {
          value: "2",
          label: "初中",
        },
        {
          value: "1",
          label: "高中",
        },
      ],
      options1: [
        {
          value: "语文",
          label: "语文",
        },
        {
          value: "数学",
          label: "数学",
        },
        {
          value: "英语",
          label: "英语",
        },
        {
          value: "政治",
          label: "政治",
        },
        {
          value: "历史",
          label: "历史",
        },
        {
          value: "地理",
          label: "地理",
        },
        {
          value: "物理",
          label: "物理",
        },
        {
          value: "化学",
          label: "化学",
        },
        {
          value: "生物",
          label: "生物",
        },
      ],
      value: "1",
      value1: "语文",
    };
  },
  components: {
    chat,
  },
  watch: {},
  mounted() {
    setTimeout(()=>{
      if(this.$route.path=='/intelligenceClass'&&this.$route.query.auto=='1'){
        this.$router.push('/index')
      }
    },10000)
  },
  beforeDestroy() {},
  methods: {
    backhome() {
      this.$router.push("/index");
    },
    changeSchoolType(row) {
      this.schoolType = row;
      this.$refs.chat.getHistory(this.schoolType);
    },
    changeTheme() {
      this.value1 = "";
      if (this.value == "1") {
        this.options1 = [
          {
            value: "语文",
            label: "语文",
          },
          {
            value: "数学",
            label: "数学",
          },
          {
            value: "英语",
            label: "英语",
          },
          {
            value: "政治",
            label: "政治",
          },
          {
            value: "历史",
            label: "历史",
          },
          {
            value: "地理",
            label: "地理",
          },
          {
            value: "物理",
            label: "物理",
          },
          {
            value: "化学",
            label: "化学",
          },
          {
            value: "生物",
            label: "生物",
          },
        ];
      } else if (this.value == "2") {
        this.options1 = [
          {
            value: "语文",
            label: "语文",
          },
          {
            value: "数学",
            label: "数学",
          },
          {
            value: "英语",
            label: "英语",
          },
          {
            value: "社会",
            label: "社会",
          },
          {
            value: "科学",
            label: "科学",
          },
        ];
      }
      this.$refs.chat.clearText();
    },
    changeHistory() {
      this.$refs.chat.changeHis(this.value, this.value1);
    },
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
    height: 19%;
    position: relative;
    background-image:url('~@/assets/school/schooltitle.png');
    background-size:cover;
    background-position:center center;
    display:flex;
    align-items:center;
    justify-content:center;
  }
  // 
  .centercontainer {
    width: 100%;
    height: 84%;
    margin-top: -2%;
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
        height: 30%;
        background: url("~@/assets/school/righttop.png") no-repeat;
        background-size: 100% 100%;
        margin-top: 4.6%;
        display: flex;
        justify-content: center;
        align-items: center;
      }
      .bottombox {
        width: 100%;
        height: 60%;
        background: url("~@/assets/school/rightbottom.png") no-repeat;
        margin-top: 4.6%;
        background-size: 100% 100%;
        color: #fff;
        position: relative;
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
<style scoped>
/* el-select 背景颜色和边框 */
.select-theme .el-select-dropdown {
  background-color: #2467A3 !important;
  border: 1px solid #0f63a0 !important;
}
.el-select:hover .el-input__inner {
  border: 1px solid #0f63a0 !important;
  color:#fff
}
::v-deep .select-theme .el-select-dropdown__list {
  background: #2467A3;
  border: none;
  color:#fff
}
::v-deep .el-select-dropdown {
  background: #2467A3;
  border: none;
}
::v-deep .el-input__inner {
  background: #2467A3 !important;
  border: 1px solid #00134d;
  color: #fff;
}
::v-deep .el-select-dropdown__wrap {
  margin-bottom: -13px !important;
}
/* el-select el-option 常规字体大小  选中效果  hover效果 */
::v-deep .el-select-dropdown__item,
::v-deep .el-dropdown-menu {
  font-size: 1rem;
  font-family: Source Han Sans SC;
}
::v-deep .el-select-dropdown__item span,
::v-deep .el-dropdown-menu__item {
  color: rgba(109, 209, 255, 0.5);
}

::v-deep .el-select-dropdown__item.selected,
::v-deep .el-select-dropdown.is-multiple .el-select-dropdown__item.selected {
  color: rgba(109, 209, 255, 1);
  background-color: rgba(6, 106, 155, 0.4);
}
::v-deep .el-select-dropdown__item.selected span {
  color: #6dd1ff;
}
::v-deep .el-select-dropdown__item.hover,
::v-deep .el-select-dropdown.is-multiple .el-select-dropdown__item.selected.hover {
  background-color: rgba(6, 106, 155, 0.4);
}
::v-deep .el-select-dropdown__item.hover span {
  color: #6dd1ff;
}
::v-deep .el-popper .popper__arrow {
  border-bottom-color: #0f63a0 !important;
}
::v-deep .el-popper ::v-deep .popper__arrow::after {
  border-bottom-color: #052043 !important;
}
@media screen and (min-width: 2500px) {
  .container11 {
    zoom: 1.5 !important;
  }
}
</style>
