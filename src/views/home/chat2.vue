<template>
  <section class="containerchat">
    <div class="bottomBox">
      <div style="width:100%;height:10%;background: #343C56;display:flex;justify-content: center;align-items: center;font-size:2.3em">
       {{ currentName }}
      </div>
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
            <div class="chat-wrapper" v-for="(item,index) in chatList" :key="index">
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
  props: ["type","currentName"],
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
    // this.userId = this.$store.state.user.userinfo.userId;
    // this.getHistory();
    // this.getWebsocket()
    this.initQA(0)
  },
  beforeDestroy() {},
  methods: {
    initQA(i){
      if(i==0){
        this.chatList = [
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '你好，我是你的睡眠治疗助手。我可以帮助你学习和实践CBTI失眠治疗方法。你想从哪个模块开始呢？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '我想先从睡眠限制开始。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '好的。睡眠限制疗法的目的是减少你在床上的时间，使得睡眠变得更加有效。让我们首先确定你的床上时间。你通常什么时候上床，什么时候起床？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '好的，那你在床上的时间是10小时。现在，你每晚实际睡眠多久？',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '大概只有6小时。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '我想先从睡眠限制开始。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '好的，那我们可以试试将你的床上时间限制到6.5小时，也就是从晚上10点半到早上5点。你觉得这样可以接受吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '我可以试试看。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好，这就是睡眠限制疗法的一个基本步骤。如果你在实施过程中有任何问题，都可以随时向我提问。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          }
        ]
      }else if(i==1){
        this.chatList = [
        {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '我想了解一下刺激控制。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '好的，刺激控制疗法的目标是建立床和睡眠之间的正面联系。这就意味着你应该只在感到疲倦的时候上床，并且只在床上进行睡眠或性行为。如果你在床上20分钟后还没有入睡，那就起床去做一些放松的活动，直到感到疲倦再回床上。你觉得这样做可以吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '我可以试试看。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好，记住，如果你在实施过程中有任何问题，都可以随时向我提问。我会一直在这里帮助你的。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
        ]
      }else if(i==2){
        this.chatList = [
        {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '当然，接下来我们可以讨论放松训练。放松训练是一种帮助你放松身心的技术，有助于入睡。你有兴趣学习放松训练吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '是的，我对放松训练很感兴趣。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '非常好。放松训练包括深呼吸、渐进性肌肉松弛和冥想等技术。我们可以从深呼吸开始。你可以坐在一个舒适的位置上，闭上眼睛，然后慢慢地深呼吸。每次呼气时，尽量放松身体。你可以试试看吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '好的，我试试看。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好。当你感到紧张或焦虑时，可以随时进行深呼吸来帮助你放松。如果你想学习其他放松训练技术，比如渐进性肌肉松弛或冥想，也可以告诉我。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: '我想学习渐进性肌肉松弛。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '渐进性肌肉松弛是一种通过有意识地放松和紧张肌肉来帮助你放松的技术。你可以从头部开始，逐渐放松每个身体部位的肌肉，直到脚趾。你可以试试看吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 好的，我试试看。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好。记住，放松训练需要一些练习和耐心。如果你在实施过程中有任何问题，都可以随时向我提问。我会一直在这里帮助你的。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          }
        ]
      }else if(i==3){
        this.chatList = [
        {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '当然，接下来我们可以讨论睡眠卫生。睡眠卫生是一系列良好的睡眠习惯和环境条件，有助于提高睡眠质量。你有兴趣了解睡眠卫生吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 是的，我对睡眠卫生很感兴趣。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },{
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好。首先，保持规律的睡眠时间是非常重要的。尽量每天在相同的时间上床睡觉和起床，包括周末。这有助于调整你的生物钟，使你的身体更容易入睡和醒来。你觉得这个建议可行吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 是的，我会尽量保持规律的睡眠时间。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },{
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '非常好。另外，避免在睡觉前摄入咖啡因和刺激性食物，如巧克力和辛辣食物。这些物质可能会干扰你的睡眠。此外，保持一个舒适的睡眠环境也很重要。你可以保持房间的温度适宜、安静、黑暗和舒适。你觉得这些建议对你有帮助吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 是的，我会注意这些。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },{
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好。记住，睡眠卫生是一种良好的睡眠习惯和环境条件的综合体。如果你在实施过程中有任何问题，都可以随时向我提问。我会一直在这里帮助你的。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 谢谢你的帮助！',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },{
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: ' 不客气！如果你还想了解其他治疗模块，比如认知疗法，也可以随时告诉我。我会一直陪伴在你身边，帮助你克服失眠问题。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
        ]
      }else if(i==4){
        this.chatList = [
        {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '当然，接下来我们可以讨论认知疗法。认知疗法是一种通过改变思维方式和态度来帮助你克服失眠问题的治疗方法。你有兴趣了解认知疗法吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 是的，我对认知疗法很感兴趣。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好。认知疗法的核心理念是认识到负面思维和信念对睡眠问题的影响，并学会转变这些思维方式。一个常见的认知疗法技巧是认知重构，它包括识别和挑战负面思维，并替换为更积极和合理的想法。你觉得这个技巧可行吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 是的，我会尝试识别和挑战负面思维。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '非常好。另外，保持积极的睡眠态度也很重要。避免将睡眠视为一种压力或焦虑的来源，而是尝试采取放松和平静的态度。此外，建立一个稳定的睡前放松习惯，如阅读、冥想或温暖的浴缸，可以帮助你放松身心，准备入睡。你觉得这些建议对你有帮助吗？',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaobai.jpg"),
              name: '访客',
              time: this.getTime(),
              msg: ' 是的，我会尝试保持积极的睡眠态度和建立睡前放松习惯。',
              chatType: 0, //信息类型，0文字，1图片
              uid: "1001", //uid
              id:Math.random().toString(36).slice(2)
          },
          {
            headImg: require("@/assets/bedroom/xiaojin.jpg"),
            name: "人工智能",
            time: this.getTime(),
            msg: '很好。记住，认知疗法需要一些练习和耐心。如果你在实施过程中有任何问题，都可以随时向我提问。我会一直在这里帮助你的。',
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id:Math.random().toString(36).slice(2)
          }
        ]
      }
      this.scrollBottom()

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
    getWebsocket(){
      var _this = this;
      var ws = new WebSocket("ws://127.0.0.1:8000/ws/q");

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
          // console.log(msg);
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
          } else if (msg.role == "assistant") {
            let chatMsg = {
              headImg: require("../../assets/bedroom/xiaobai.jpg"),
              name: "管家",
              time: _this.getTime(),
              msg: msg.content,
              chatType: 0, //信息类型，0文字，1图片
              uid: "1002", //uid
            };
            _this.sendMsg(chatMsg);
            // 返回的要显示也要读
            _this.initSpeak(msg.content);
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
    link(){
      this.$http
        .get("http://127.0.0.1:8080/mqtt/pittsburgh")
        .then((res) => {
          
        });
      // this.$http
      //   .get("http://127.0.0.1:5000/run-function")
      //   .then((res) => {
          
      //   });
        this.$http
        .get("http://124.223.19.118:5000/run-function")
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
.inputs::placeholder {
  color: #8E929E !important;
}

.containerchat {
  width: 100%;
  height: 100%;
  overflow: hidden;
  position: relative;
  color: #fff;
  border:1px solid #133365;
  border-radius: 4px;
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
  height: 78%;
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
