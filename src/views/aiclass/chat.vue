<template>
  <section class="containerchat">
    <div class="headerhistory">
      <div
        style="
          float: right;
          height: 100%;
          display: flex;
          justify-content: center;
          align-items: center;
          position: absolute;
          right: -6%;
          cursor: pointer;
          z-index: 99999;
        "
        @click="clearHistory"
      >

        <img src="~@/assets/bedroom/resetHistory.png" style="width: 8%" />
        <span style="font-size: 20px; margin-left: 10px; margin-right: 40px"
          >清除历史</span
        >
      </div>
    </div>
    <div class="bottomBox">
      <div class="contact">
        <div class="contactbox">
          <div class="searchbox">
            <textarea
              class="inputs"
              v-model="inputMsg"
              @keyup.enter="sendText"
              ref="inputNameCardN"
            />
            <!-- <div class="send boxinput" @click="sendText">
                
                <img src="~@/assets/bedroom/queren.png" alt="" />
              </div> -->
            <el-button
              @click="sendText"
              style="
                position: absolute;
                right: 4%;
                top: 100%;
                width: 100px;
                height: 41px;
                background: rgba(255, 255, 255, 0.5);
                color: #fff;
                border: none;
                font-size: 20px;
                line-height: 15px;
              "
              >发送</el-button
            >
          </div>
          <div class="overflowbox" ref="chatContent">
            <div class="chat-wrapper" v-for="item in chatList" :key="item.id">
              <div class="chat-friend" v-if="item.uid !== '1001'">
                <div class="info-time">
                  <img :src="item.headImg" alt="" />
                  <span>{{ item.name }}</span>
                  <span>{{ item.time }}</span>
                </div>
                <div
                  class="chat-text"
                  v-if="item.chatType == 0"
                  style="padding-bottom: 33px"
                >
                  <div v-html="item.msg"></div>
                  <img
                    src="~@/assets/bedroom/copy.png"
                    style="
                      width: 28px;
                      height: auto;
                      cursor: pointer;
                      position: absolute;
                      right: 5%;
                      bottom: 5%;
                    "
                    @click="copy(item)"
                  />
                </div>
                <div class="chat-img" v-if="item.chatType == 1">
                  <img
                    :src="item.msg"
                    alt="表情"
                    v-if="item.extend.imgType == 1"
                    style="width: 100px; height: 100px"
                  />
                  <el-image
                    :src="item.msg"
                    :preview-src-list="srcImgList"
                    v-else
                  >
                  </el-image>
                </div>

                <div class="chat-img" v-if="item.chatType == 2">
                  <div class="word-file">
                    <FileCard
                      :fileType="item.extend.fileType"
                      :file="item.msg"
                    ></FileCard>
                  </div>
                </div>
              </div>
              <div class="chat-me" v-else>
                <div class="chat-img" v-if="item.chatType == 1">
                  <img
                    :src="item.msg"
                    alt="表情"
                    v-if="item.extend.imgType == 1"
                    style="width: 100px; height: 100px"
                  />
                  <el-image
                    style="max-width: 300px; border-radius: 10px"
                    :src="item.msg"
                    :preview-src-list="srcImgList"
                    v-else
                  >
                  </el-image>
                </div>
                <div class="chat-img" v-if="item.chatType == 2">
                  <div class="word-file">
                    <FileCard
                      :fileType="item.extend.fileType"
                      :file="item.msg"
                    ></FileCard>
                  </div>
                </div>
                <div class="info-time">
                  <span>{{ item.name }}</span>
                  <span>{{ item.time }}</span>
                  <img :src="item.headImg" alt="" />
                </div>
                <div class="chat-text" v-if="item.chatType == 0">
                  <div v-html="item.msg"></div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script>
// import { fetchEventSource } from "@microsoft/fetch-event-source";
import {marked} from "marked"; //解析mardown语法的库
import {hljs} from "highlight.js"; //对代码进行语法高亮的库
import { listChat1, resetChat } from "@/api/login";
export default {
  name: "",
  props: ["type"],
  data() {
    return {
      //  postUrl: 'https://test-chat-faisolcnaw.ap-northeast-1.fcapp.run/chat',
      // postUrl:
      //   "https://service-8x8ys54m-1316092519.usw.apigw.tencentcs.com/release/chat",
      postUrl: "http://124.222.15.162:8080/chat",
      inputMsg: "",
      chatList: [],
      speech: null,
      flag: true,
      markString: "",
      htmlString: "",
      sendmessage: "",
      text: "",
      schoolType: 1,
      es: null,
      flag1: false,
      text1: "",
      listType: '0',
      chatId: "",
      userId: "",
    };
  },
  destroyed() {
    this.cancelMsg();
  },
  watch: {
    //监听markString变化
    markString: function (value) {
      marked.setOptions({
        renderer: new marked.Renderer(),
        gfm: true,
        tables: true,
        breaks: true,
        pedantic: false,
        sanitize: false,
        smartLists: true,
        smartypants: false,
      });
      this.htmlString = marked(value);
    },

    //监听htmlString并对其高亮
    htmlString: function (value) {
      this.$nextTick(() => {
        const codes = document.querySelectorAll("pre code");
         console.log(codes)
        // elem 是一个 object
        codes.forEach((elem) => {
          elem.innerHTML =
            "<ul><li>" +
            elem.innerHTML.replace(/\n/g, "\n</li><li>") +
            "\n</li></ul>";
          hljs.highlightBlock(elem);
        });
      });
    },
  },
  mounted() {
    this.userId = this.$store.state.user.userinfo.userId;
    this.getHistory();
  },
  beforeDestroy() {},
  methods: {
    clearHistory() {
      resetChat({ chatType: this.listType }).then((res) => {
        this.$message({
          message: "清除成功",
          type: "success",
        });
        this.chatList = [];
        this.chatId =
            this.userId.toString() + new Date().getTime().toString();
      });
    },
    sendText() {
      this.cancelMsg();
      if (!this.flag) {
        return this.$message({
          message: "一次只能回答一个问题哦~",
          type: "warning",
        });
      }
      if (!this.inputMsg) {
        return this.$message({
          message: "消息不能为空哦~",
          type: "warning",
        });
      }
      this.percentage = 0;
      this.timer3 = setInterval(() => {
        this.percenTageChange();
      }, 100);
      this.flag = false;
      marked.setOptions({
        renderer: new marked.Renderer(),
        gfm: true,
        tables: true,
        breaks: true,
        pedantic: false,
        sanitize: false,
        smartLists: true,
        smartypants: false,
      });
      this.sendmessage = marked(this.inputMsg);
      if (this.inputMsg) {
        let chatMsg = {
          headImg: require("@/assets/bedroom/xiaobai.jpg"),
          name: this.$store.state.user.userinfo.nickName,
          time: this.getTime(),
          msg: this.sendmessage,
          chatType: 0, //信息类型，0文字，1图片
          uid: "1001", //uid
        };
        this.sendMsg(chatMsg);
        this.getChatMsg(this.inputMsg);
        this.inputMsg = "";
      } else {
        this.$message({
          message: "消息不能为空哦~",
          type: "warning",
        });
      }
    },
    getHistory() {
      listChat1().then((res) => {
        if (res.data.dtos.length == 0) {
          this.chatId =
            this.userId.toString() + new Date().getTime().toString();
            this.chatList = []
          //判断为新会话
        } else {
          this.chatId = res.data.dtos[res.data.dtos.length - 1].chatId;
          this.chatList = []
          res.data.dtos.forEach((item) => {
            marked.setOptions({
              renderer: new marked.Renderer(),
              gfm: true,
              tables: true,
              breaks: true,
              pedantic: false,
              sanitize: false,
              smartLists: true,
              smartypants: false,
            });

            this.htmlString = marked(item.a);
            console.log( this.htmlString)
            let msg2 = marked(item.q);
            let chatMsg = {
              headImg: require("@/assets/bedroom/xiaojin.jpg"),
              name: "人工智能",
              time: item.ansTime,
              msg: this.htmlString,
              chatType: 0, //信息类型，0文字，1图片
              uid: "1002", //uid
            };
            let chatMsg2 = {
              headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: this.$store.state.user.userinfo.nickName,
              time: item.quesTime,
              msg: msg2,
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
            };
            this.chatList.push(chatMsg2);
            this.chatList.push(chatMsg);

            this.scrollBottom();
          });
        }
      });
    },
    //加粗
    addBold() {
      this.changeSelectedText("**", "**");
    },

    //斜体
    addItalic() {
      this.changeSelectedText("***", "***");
    },

    addUnderline() {
      this.changeSelectedText("<u>", "</u>");
    },

    changeSelectedText(startString, endString) {
      let t = this.$refs.ref_md_edit;
      if (window.getSelection) {
        if (t.selectionStart != undefined && t.selectionEnd != undefined) {
          let str1 = t.value.substring(0, t.selectionStart);
          let str2 = t.value.substring(t.selectionStart, t.selectionEnd);
          let str3 = t.value.substring(t.selectionEnd);

          let result = str1 + startString + str2 + endString + str3;
          t.value = result;
          this.markString = t.value;
        }
      }
    },
    speechInit() {
      this.speech = new Speech();
      this.speech.setLanguage("zh-CN");
      this.speech.init().then(() => {
        console.log("语音播报初始化完成...");
      });
    },
    yystop(){
      this.synth.pause()
    },
    yyjx(){
      this.synth.resume()
    },
    percenTageChange() {
      // console.log(this.percentage)
      if (this.percentage == 99) {
        clearInterval(this.timer3);
        this.timer3 = null;
        return;
      }
      this.percentage += 1;
    },
    cancelMsg() {
      console.log(this.synth);
      if (this.synth) {
        const msg = new SpeechSynthesisUtterance();
        msg.text = "";
        msg.lang = "zh-CN";
        this.synth.cancel(msg); // 取消该次语音播放
      }
    },
    //语音播报
    speak(text) {
      this.speech.speak({ text: "text" }).then(() => {
        console.log("播报完成...");
      });
    },
    closeWarming() {
      this.showwarming = false;
    },
    copy(item) {
      var text = item.msg;
      var oInput = document.createElement("input");
      oInput.value = text;
      document.body.appendChild(oInput);
      oInput.select();
      document.execCommand("copy");
      oInput.remove();

      this.$message({
        message: "复制成功",
        type: "success",
      });
    },
    getTime() {
      const dateTime = new Date();

      const year = dateTime.getFullYear();
      const month =
        dateTime.getMonth() + 1 > 9
          ? dateTime.getMonth() + 1
          : "0" + (dateTime.getMonth()+1);
      const day =
        dateTime.getDate() > 9 ? dateTime.getDate() : "0" + dateTime.getDate();

      const hour =
        dateTime.getHours() > 9
          ? dateTime.getHours()
          : "0" + dateTime.getHours();
      const minute =
        dateTime.getMinutes() > 9
          ? dateTime.getMinutes()
          : "0" + dateTime.getMinutes();
      const second =
        dateTime.getSeconds() > 9
          ? dateTime.getSeconds()
          : "0" + dateTime.getSeconds();

      return `${year}-${month}-${day} ${hour}:${minute}:${second}`;
    },
    //发送信息
    sendMsg(msgList) {
      this.chatList.push(msgList);

      this.scrollBottom();
      this.$refs.inputNameCardN.focus();
    },
    getMsg(item){
       this.inputMsg = `我昨晚睡觉时长7.5小时，平均呼吸是16次/分钟，体温是${item.tw}℃，脉搏是${item.mb}次/分，血压是${item.xy1}/${item.xy2}mmHg,血氧浓度是${item.xy}%，请给我一些健康建议以及睡眠评分`
       this.sendText()
    },
    getChatMsg(msg) {
      this.typingTexts = [""];
      this.aaa = false;
      this.$http
        .post(this.postUrl, {
          message: msg,
          chatType: this.listType,
          userId: this.userId,
          chatId: this.chatId,
        })
        .then(
          (res) => {
          this.flag = true;
          this.aaa = true;
          marked.setOptions({
            renderer: new marked.Renderer(),
            gfm: true,
            tables: true,
            breaks: true,
            pedantic: false,
            sanitize: false,
            smartLists: true,
            smartypants: false,
          });
          console.log(res.data);
          this.htmlString = marked(res.data);
          // this.text = res.data;
          clearInterval(this.timer3);
          this.timer3 = null;
          this.percentage = 100;
          this.typingTexts = [res.data];
          let chatMsg = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: this.htmlString,
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg);
          this.initSpeak(res.data);
        },
        (err)=>{
          this.$message({
              message: "服务器报错",
              type: "warning",
            });
          this.flag = true
        });
    },
    animation(obj, target, fn1) {
      // console.log(fn1);
      // fn是一个回调函数，在定时器结束的时候添加
      // 每次开定时器之前先清除掉定时器
      clearInterval(obj.timer);
      obj.timer = setInterval(function () {
        // 步长计算公式  越来越小
        // 步长取整
        var step = (target - obj.scrollTop) / 10;
        step = step > 0 ? Math.ceil(step) : Math.floor(step);
        if (obj.scrollTop >= target) {
          clearInterval(obj.timer);
          // 如果fn1存在，调用fn
          if (fn1) {
            fn1();
          }
        } else {
          // 每30毫秒就将新的值给obj.left
          obj.scrollTop = obj.scrollTop + step;
        }
      }, 10);
    },
    //获取窗口高度并滚动至最底层
    scrollBottom() {
      var  _this = this;
      this.$nextTick(() => {
        let scrollEl = _this.$refs.chatContent;
        scrollEl.scrollTo({ top: 9999999, behavior: 'smooth' });
      });
    },
    initSpeak(message) {
      this.synth = window.speechSynthesis; // 启用文本
      const msg = new SpeechSynthesisUtterance();
      msg.text = message;
      msg.lang = "zh-CN"; // 使用的语言:中文
      msg.volume = 2; // 声音音量：1
      msg.rate = 1.5; // 语速：1
      msg.pitch = 1.2; // 音高：1
      this.synth.speak(msg); // 播放
    },
  },
};
</script>

<style lang="scss" scoped>
* {
  font-family: "思源黑体" !important;
}
.containerchat {
  width: 100%;
  height: 100%;
  overflow: hidden;
  position: relative;
  color: #fff;
  .headerhistory {
    width: 100%;
    height: 11%;
    background: rgba(248, 248, 248, 0.14);
    display: flex;
    align-items: center;
    padding-left: 2%;
    position: relative;
  }
}
.bottomBox {
  width: 100%;
  height: 89%;
}
.boxinput {
  width: 50px;
  height: 50px;
  background-color: rgb(66, 70, 86);
  border-radius: 15px;
  border: 1px solid rgb(80, 85, 103);
  position: relative;
  cursor: pointer;
  margin-left: 20px;
  margin-top: 5%;
  img {
    width: 30px;
    height: 30px;
    position: absolute;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
  }
}

.send {
  background-color: rgb(29, 144, 245);
  border: 0;
  transition: 0.3s;
  box-shadow: 0px 0px 5px 0px rgba(0, 136, 255);

  &:hover {
    box-shadow: 0px 0px 10px 0px rgba(0, 136, 255);
  }
}
.inputs {
  width: 97%;
  height: 100px;
  background-color: rgba(255, 255, 255, 0.2);
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  padding: 10px 10% 10px 10px;
  box-sizing: border-box;
  transition: 0.2s;
  font-size: 20px;
  color: #fff;
  font-weight: 100;

  &:focus {
    outline: none;
  }
}
.chat-wrapper {
  position: relative;
  word-break: break-all;
  .chat-friend {
    width: 100%;
    float: left;
    margin-bottom: 20px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: flex-start;
    position: relative;
    .chat-text {
      max-width: 70%;
      padding: 20px 20px 40px 20px;
      border-radius: 15px 15px 15px 15px;
      background-color: rgba(255, 255, 255, 0.2);
      position: relative;
      color: #fff;
      font-size: 15px;
      margin-left: 3%;
      overflow: hidden;
    }
    .chat-img {
      img {
        width: 100px;
        height: 100px;
      }
    }
    .info-time {
      margin: 10px 0;
      color: #fff;
      font-size: 14px;
      img {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        vertical-align: middle;
        margin-right: 10px;
      }
      span:last-child {
        color: #fff;
        margin-left: 10px;
        vertical-align: middle;
      }
    }
  }
  .chat-me {
    width: 100%;
    float: right;
    margin-bottom: 20px;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-end;
    margin-right: 3%;
    .chat-text {
      float: right;
      max-width: 70%;
      padding: 10px 20px 10px 20px;
      border-radius: 15px 15px 15px 15px;
      background-color: rgba(255, 255, 255, 0.2);
      position: relative;
      color: #fff;
      font-size: 15px;
      right: 3%;
    }
    .chat-img {
      img {
        max-width: 300px;
        max-height: 200px;
        border-radius: 10px;
      }
    }
    .info-time {
      margin: 10px 0;
      color: #fff;
      font-size: 14px;
      display: flex;
      justify-content: flex-end;

      img {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        vertical-align: middle;
        margin-left: 10px;
      }
      span {
        line-height: 30px;
      }
      span:first-child {
        color: #fff;
        margin-right: 10px;
        vertical-align: middle;
      }
    }
  }
}

.contact {
  width: 100%;
  height: 85%;
  padding: 1% 1% 0 2%;
}

.contactbox {
  width: 100%;
  height: 100%;
  position: relative;

  .searchbox {
    position: absolute;
    bottom: -2%;
    width: 100%;
    height: 50px;
    display: flex;
  }

  .overflowbox {
    width: 100%;
    height: 85%;
    overflow-y: scroll;
  }
}
@media screen and (min-width: 2500px) {
  .containerchat {
    zoom: 1.5;
  }
}
</style>
