<template>
  <section class="containerchat">
    <div class="bottomBox">
      <div class="contact">
        <div class="contactbox">
          <div class="searchbox">
            <textarea
              class="inputs"
              v-model="inputMsg"
              @keyup.enter="sendText"
              ref="inputNameCardN"
              placeholder="请输入内容或直接唤醒管家语音对话"
            />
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
import TtsRecorder from "../error/js2/audio.js";
const ttsRecorder1 = new TtsRecorder();
export default {
  name: "",
  props: ["type"],
  data() {
    return {
      //  postUrl: 'https://test-chat-faisolcnaw.ap-northeast-1.fcapp.run/chat',
      // postUrl:
      //   "https://service-8x8ys54m-1316092519.usw.apigw.tencentcs.com/release/chat",
      postUrl: "http://124.222.15.162:8080/xfxh/chat",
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
    this.userId = 10000;
    this.chatId = this.userId.toString() + new Date().getTime().toString();
    // this.getHistory();
    this.getWebsocket()
    // this.setHis()
  },
  beforeDestroy() {},
  methods: {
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
    setHis(){
            let chatMsg2 = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '是否有入睡困难的情况？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg2);
            let chatMsg = {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
            name: '访客',
            time: this.getTime(),
            msg: '昨晚翻来翻去十几分钟都睡不着',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1001", //uid
          };
          this.sendMsg(chatMsg);

          let chatMsg22 = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '夜间是否易醒或早醒？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg22);
            let chatMsg11 = {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
            name: '访客',
            time: this.getTime(),
            msg: '不太会，睡得挺深的',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1001", //uid
          };
          this.sendMsg(chatMsg11);

          let chatMsg222 = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '夜间是否会去厕所？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg222);
            let chatMsg111 = {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
            name: '访客',
            time: this.getTime(),
            msg: '不会',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1001", //uid
          };
          this.sendMsg(chatMsg111);

          let chatMsg2222 = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '夜间是否会疼痛不适？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg2222);
            let chatMsg1111 = {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
            name: '访客',
            time: this.getTime(),
            msg: '没有，没有感觉到疼痛',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1001", //uid
          };
          this.sendMsg(chatMsg1111);


          let chatMsg22222 = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '是否服用药物助眠？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg22222);
            let chatMsg11111 = {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
            name: '访客',
            time: this.getTime(),
            msg: '昨天没有吃，但有时候睡不着会吃褪黑素。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1001", //uid
          };
          this.sendMsg(chatMsg11111);

          let chatMsg222222 = {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '问卷回答完毕！',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg222222);
    },
    // setHis(){
    //   let chatMsg = {
    //       headImg: require("@/assets/bedroom/xiaobai.jpg"),
    //       name: '访客',
    //       time: this.getTime(),
    //       msg: '是否有入睡困难的情况？',
    //       chatType: 0, //信息类型，0文字，1图片
    //       uid: "1001", //uid
    //     };
    //     this.sendMsg(chatMsg);
    //     marked.setOptions({
    //           renderer: new marked.Renderer(),
    //           gfm: true,
    //           tables: true,
    //           breaks: true,
    //           pedantic: false,
    //           sanitize: false,
    //           smartLists: true,
    //           smartypants: false,
    //         });
    //         let msg = '根据您提供的信息，总的来说，您的睡眠质量看起来比较良好。以下是我根据各项参数的细致分析：</br>1. 睡眠时间：您从23:00到6:00睡觉，这意味着您的睡眠时间约为7小时。这是符合成年人每晚所需的推荐睡眠时间（7-9小时）的。</br> 2. 呼吸频率：您的呼吸频率为每分钟21次，这在成年人的正常范围内（12-20次/分钟）。 </br>3. 心率：平均心率68次/分钟也在正常范围内。 </br>4. 打鼾和体动：打鼾45次和体动3次可能暗示睡眠过程中有些许打扰。打鼾可能是因为睡眠呼吸暂停，也可能是因为睡眠位置，如果打鼾持续严重，建议寻求医生的帮助。体动不多，暗示睡眠过程中较为稳定。 </br>5. 环境参数：室内的PM2.5, TVOC, 二氧化碳浓度都在正常范围内，说明室内空气质量良好。室温25.2℃和相对湿度65.3%都在理想的舒适范围内，有利于保证良好的睡眠质量。室内光照和噪音也在合理的范围，不会影响睡眠。 </br>总体而言，您的睡眠质量是良好的，但如果打鼾问题持续存在，可能需要进一步的医学评估，以排除潜在的健康问题，如睡眠呼吸暂停症等。 '
    //         this.htmlString = marked(msg);
    //         let chatMsg2 = {
    //         headImg: require("@/assets/bedroom/xiaojin.jpg"),
    //         name: "人工智能",
    //         time: this.getTime(),
    //         msg: this.htmlString,
    //         chatType: 0, //信息类型，0文字，1图片
    //         uid: "1002", //uid
    //         id: this.chatList.length,
    //       };
    //       this.sendMsg(chatMsg2);
    // },
    getWebsocket(){
      var _this = this;
      // var ws = new WebSocket("ws://172.16.23.208:8080/ws/q");
      var ws = new WebSocket("ws://127.0.0.1:8080/ws/q");

      // 连接成功时触发
      ws.onopen = function (item) {
        // console.log(item)
        console.log("链接成功");
      };
      // 连接失败时触发
      ws.onerror = function () {
        console.log("链接失败");
      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function (MessagEvent) {
        if (MessagEvent && MessagEvent.data) {
          var msg = JSON.parse(MessagEvent.data);
          console.log(msg);
          if (msg.role == "user") {
            if (msg.flag == "1") {
              //只用读不用显示
              _this.initSpeak(msg.content);
            } else {
              let chatMsg = {
                headImg: require("../../assets/bedroom/xiaojin.jpg"),
                name: "User",
                time: _this.getTime(),
                msg: msg.content,
                chatType: 0, //信息类型，0文字，1图片
                uid: "1001", //uid
                id: _this.chatList.length,
              };
              _this.sendMsg(chatMsg);
              // 要显示不要读
            }
          } else if (msg.role == "system") {
            let chatMsg = {
              headImg: require("../../assets/bedroom/xiaobai.jpg"),
              name: "人工智能",
              time: _this.getTime(),
              msg: msg.content,
              chatType: 0, //信息类型，0文字，1图片
              uid: "1002", //uid
            };
            _this.sendMsg(chatMsg);
            // 返回的要显示也要读
            _this.initSpeak(msg.content);
          }else if(msg.role=='end'){
            _this.$emit('callback')
          }
        }
        // if(msg.presenceTargetType){
        //   console.log(msg)
        // }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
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
      // console.log(this.synth);
      // if (this.synth) {
      //   const msg = new SpeechSynthesisUtterance();
      //   msg.text = "";
      //   msg.lang = "zh-CN";
      //   this.synth.cancel(msg); // 取消该次语音播放
      // }
      ttsRecorder1.stop();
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
      // this.$refs.inputNameCardN.focus();
    },
    link(){
      this.$http
        // .get("http://172.16.17.34:8080/mqtt/pittsburgh")
        .get("http://127.0.0.1:8080/mqtt/pittsburgh")
        .then((res) => {
          if(res.data.code==500){
          this.$message.error('请两分钟后重试');

          }
        });
      // this.$http
      //   .get("http://127.0.0.1:5000/run-function")
      //   .then((res) => {
          
      //   });
        this.$http
        .post("http://127.0.0.1:5000/run-function")
        .then((res) => {
          
        });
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
      let _this = this;
      this.$nextTick(() => {
        const scrollDom = this.$refs.chatContent;
        _this.animation(
          scrollDom,
          scrollDom.scrollHeight - scrollDom.offsetHeight
        );
      });
    },
    // initSpeak(message) {
    //   this.synth = window.speechSynthesis; // 启用文本
    //   const msg = new SpeechSynthesisUtterance();
    //   msg.text = message;
    //   msg.lang = "zh-CN"; // 使用的语言:中文
    //   msg.volume = 2; // 声音音量：1
    //   msg.rate = 1.5; // 语速：1
    //   msg.pitch = 1.2; // 音高：1
    //   this.synth.speak(msg); // 播放
    // },
    initSpeak(message) {
      this.cancelMsg();
      // this.synth = window.speechSynthesis; // 启用文本
      // const msg = new SpeechSynthesisUtterance();
      // msg.text = message;
      // msg.lang = "zh-CN"; // 使用的语言:中文
      // msg.volume = 2; // 声音音量：1
      // msg.rate = 1.4; // 语速：1
      // msg.pitch = 1; // 音高：1
      // // console.log(this.synth, msg);
      // this.synth.speak(msg); // 播放
      //要合成的文本
      //  if(message.code!=500){
      ttsRecorder1.setParams({
        // 文本内容
        text: message,
        // 角色
        voiceName: "x4_lingxiaoshan_casualnews",
        // 语速
        speed: 55,
        // 音量
        voice: 70,
      });
      ttsRecorder1.start();
      //  }
    },
  },
};
</script>

<style lang="scss" scoped>
* {
  font-family: "思源黑体" !important;
}
.inputs::placeholder {
  color: #8E929E !important;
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
  height: 100%;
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
  height: 88%;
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
    padding-top:30px;
  }
}
@media screen and (min-width: 2500px) {
  .containerchat {
    zoom: 1.5;
  }
}
</style>
