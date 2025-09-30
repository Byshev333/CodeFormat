package client;

import dataBase.Figures;
import dataBase.ListInfo;
import java.io.DataInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.Socket;
import javax.swing.JOptionPane;
import msg.*;
import tools.DialogTool;
import tools.PackageTool;
import tools.ParseTool;

/**
 * ChatClient ¸ÃÀàÓÃÓÚÓë·þÎñÆ÷½øÐÐÍ¨ÐÅ
 *
 * @author He11o_Liu
 */
public class ChatClient extends Thread {
  private String ServerIP;
  private int port;
  private Socket client;
  private static int OwnJKNum; // µ±µÇÂ½³É¹¦ºó£¬¾Í¸ÃChatClientµÄÎ¨Ò»JKºÅ
  private InputStream ins;
  private OutputStream ous;

  /**
   * ChatClientµÄ¹¹½¨º¯Êý
   *
   * @param ServerIP ·þÎñÆ÷µÄIP
   * @param port ¶Ë¿Ú
   */
  public ChatClient(String ServerIP, int port) {
    this.ServerIP = ServerIP;
    this.port = port;
  }

  /** ²»¶ÏµÄ´¦Àí´Ó·þÎñÆ÷·¢À´µÄÐÅÏ¢ */
  public void run() {
    while (true) {
      try {
        processMsg();
      } catch (IOException e) {
        e.printStackTrace();
        System.out.println("ÍÑÀëÖ÷½ø³ÌÓë·þÎñÆ÷¶Ï¿ªÁ¬½Ó");
        JOptionPane.showMessageDialog(null, "Óë·þÎñÆ÷¶Ï¿ªÁ¬½Ó", "ERROR", JOptionPane.ERROR_MESSAGE);
        System.exit(0);
      }
    }
  }

  /**
   * Á¬½Óµ½·þÎñÆ÷
   *
   * @return ÊÇ·ñÁ¬½Óµ½·þÎñÆ÷
   */
  public boolean ConnectServer() {
    try {
      client = new Socket(ServerIP, port);
      System.out.println("·þÎñÆ÷ÒÑÁ¬½Ó");
      ins = client.getInputStream();
      ous = client.getOutputStream(); // »ñÈ¡¸ÃÁ¬½ÓµÄÊäÈëÊä³öÁ÷
      return true;
    } catch (IOException e) {
      // e.printStackTrace();
    }
    return false;
  }

  /**
   * Register ×¢²áÓÃ»§
   *
   * @param NikeName êÇ³Æ
   * @param PassWord ÃÜÂë
   * @return ×¢²á×´Ì¬
   */
  public boolean Reg(String NikeName, String PassWord) {
    try {
      MsgReg mr = new MsgReg();
      int len = 33; // MsgRegµÄ³¤¶ÈÎª¹Ì¶¨µÄ33
      byte type = 0x01; // MsgRegÀàÐÍÎª0x01

      // ÉèÖÃMsgRegµÄ²ÎÊý
      mr.setTotalLen(len);
      mr.setType(type);
      mr.setDest(Figures.ServerJK); // ·þÎñÆ÷µÄJKºÅ
      mr.setSrc(Figures.LoginJK);
      mr.setNikeName(NikeName);
      mr.setPwd(PassWord);

      // ´ò°üMsgReg
      byte[] sendMsg = PackageTool.packMsg(mr);
      ous.write(sendMsg);

      // ½ÓÊÕ·þÎñÆ÷µÄ·´À¡ÐÅÏ¢
      byte[] data = receiveMsg();

      // ½«Êý×é×ª»»ÎªÀà
      MsgHead recMsg = ParseTool.parseMsg(data);

      if (recMsg.getType() != 0x11) { // ²»ÊÇ»ØÓ¦×¢²áÏûÏ¢
        System.out.println("Í¨Ñ¶Ð­Òé´íÎó");
        return false;
      }

      MsgRegResp mrr = (MsgRegResp) recMsg;
      // System.out.println("TestHere"+recMsg.getDest());
      if (mrr.getState() == 0) {
        /*
         * ×¢²á³É¹¦
         */
        // System.out.println("×¢²áµÄJKºÅÎª" + mrr.getDest());
        JOptionPane.showMessageDialog(null, "×¢²á³É¹¦\nJKÂëÎª" + mrr.getDest());
        return true;
      } else {
        /*
         * ×¢²áÊ§°Ü
         */
        return false;
      }
    } catch (IOException e) {
      e.printStackTrace();
    }
    System.out.println("Óë·þÎñÆ÷¶Ï¿ªÁ¬½Ó");
    return false;
  }

  /**
   * Login Ïò·þÎñÆ÷·¢ËÍµÇÂ½ÇëÇó
   *
   * @param id
   * @param pwd
   * @return ÄÜ·ñµÇÂ½
   */
  public int Login(int id, String pwd) {
    try {
      MsgLogin ml = new MsgLogin();
      int len = 23;
      byte type = 0x02;

      // ÉèÖÃMsgLoginµÄ¸÷ÖÖ¶«Î÷
      ml.setTotalLen(len);
      ml.setType(type);
      ml.setDest(Figures.ServerJK);
      ml.setSrc(id);
      ml.setPwd(pwd);
      // ´ò°üMsgLogin
      byte[] sendmsg = PackageTool.packMsg(ml);
      ous.write(sendmsg);
      // ½ÓÊÕ·þÎñÆ÷µÄ·´À¡ÐÅÏ¢
      byte[] data = receiveMsg();
      // ½«Êý×é×ª»»ÎªÀà
      MsgHead recMsg = ParseTool.parseMsg(data);
      if (recMsg.getType() != 0x22) { // ²»ÊÇµÇÂ½·´À¡ÐÅÏ¢
        System.out.println("Í¨Ñ¶Ð­Òé´íÎó");
        return 5;
      }
      MsgLoginResp mlr = (MsgLoginResp) recMsg;
      byte resp = mlr.getState();
      if (resp == 0) {
        System.out.println("µÇÂ½³É¹¦");
        OwnJKNum = id;
        return 0;
      } else if (resp == 1) {
        System.out.println("JKºÅ»òÃÜÂë´íÎó");
        return 1;
      } else if (resp == 2) {
        System.out.println("Õâ¸öÕËºÅÒÑ¾­µÇÂ½");
        return 2;
      } else {
        System.out.println("Î´Öª´íÎó");
        return 3;
      }
    } catch (Exception e) {
      e.printStackTrace();
    }

    System.out.println("Óë·þÎñÆ÷¶Ï¿ªÁ¬½Ó");
    return 4;
  }

  /**
   * ListInfo ½ÓÊÕºÃÓÑÁÐ±í
   *
   * @return
   * @throws IOException
   */
  public ListInfo getlist() throws IOException {
    byte[] data = receiveMsg();
    MsgHead recMsg = ParseTool.parseMsg(data);
    if (recMsg.getType() != 0x03) {
      System.out.println("Í¨Ñ¶Ð­Òé´íÎó");
      System.exit(0);
    }
    return packlist(recMsg);
  }

  public ListInfo packlist(MsgHead recMsg) {
    ListInfo list = new ListInfo();
    MsgTeamList mtl = (MsgTeamList) recMsg;
    list.setNickName(mtl.getUserName());
    list.setJKNum(mtl.getDest());
    list.setPic(mtl.getPic());
    list.setListCount(mtl.getListCount());
    list.setListName(mtl.getListName());
    list.setBodyCount(mtl.getBodyCount());
    list.setBodyNum(mtl.getBodyNum());
    list.setBodypic(mtl.getBodyPic());
    list.setNikeName(mtl.getNikeName());
    list.setBodyState(mtl.getBodyState());
    return list;
  }

  /**
   * Õâ¸ö·½·¨ÓÃÓÚÌí¼ÓºÃÓÑ
   *
   * @param add_id
   * @param list_name
   * @return 0 ³É¹¦
   * @return 1 ²éÎÞ´ËÈË
   * @return 2 ÒÑÓÐ´ËÈË
   * @return 3 ´´½¨´íÎó
   * @return 4 Í¨Ñ¶Ð­Òé´íÎó
   * @throws IOException
   */
  public void SendaddFriend(int add_id, String list_name) throws IOException {
    MsgAddFriend maf = new MsgAddFriend();
    byte data[] = list_name.getBytes();
    int TotalLen = 17;
    TotalLen += data.length;
    byte type = 0x05;
    maf.setTotalLen(TotalLen);
    maf.setType(type);
    maf.setDest(Figures.ServerJK);
    maf.setSrc(OwnJKNum);
    maf.setAdd_ID(add_id);
    maf.setList_name(list_name);
    byte[] sendMsg = PackageTool.packMsg(maf);
    ous.write(sendMsg);
    ous.flush();
  }

  //		System.out.println("Before");
  //		// ½ÓÊÕ·þÎñÆ÷µÄ·´À¡ÐÅÏ¢
  //		byte[] resp = receiveMsg();
  //
  //		System.out.println("After");
  //		// ½«Êý×é×ª»»ÎªÀà
  //		MsgHead recMsg = ParseTool.parseMsg(resp);
  //		if (recMsg.getType() != 0x55) {// ²»ÊÇµÇÂ½·´À¡ÐÅÏ¢
  //			System.out.println("Í¨Ñ¶Ð­Òé´íÎó");
  //			return 4;
  //		}
  //		MsgAddFriendResp mafr = (MsgAddFriendResp) recMsg;
  //		byte resp_state = mafr.getState();
  //		if (resp_state == 0x00) {
  //			System.out.println("Ìí¼Ó³É¹¦");
  //			return 0;
  //		} else if (resp_state == 0x01) {
  //			System.out.println("²éÎÞ´ËÈË");
  //			return 1;
  //		} else if (resp_state == 0x02) {
  //			System.out.println("ÒÑÓÐ´ËÈË");
  //			return 2;
  //		} else if (resp_state == 0x03) {
  //			System.out.println("´´½¨Í¨Ñ¶ÁÐ±í´íÎó");
  //			return 3;
  //		} else {
  //			System.out.println("Í¨Ñ¶Ð­Òé´íÎó");
  //		}
  //		return 4;

  /**
   * sendMsg ·¢ËÍÐÅÏ¢
   *
   * @param to
   * @param Msg
   * @throws IOException
   */
  public void sendMsg(int to, String Msg) throws IOException {
    MsgChatText mct = new MsgChatText();
    byte data[] = Msg.getBytes();
    int TotalLen = 13;
    TotalLen += data.length;
    byte type = 0x04;
    mct.setTotalLen(TotalLen);
    mct.setType(type);
    mct.setDest(to);
    mct.setSrc(OwnJKNum);
    mct.setMsgText(Msg);

    byte[] sendMsg = PackageTool.packMsg(mct);
    ous.write(sendMsg);
    ous.flush();
  }

  /*
   * Õâ¸ö·½·¨ÓÃÓÚ´ÓÊäÈëÁ÷ÖÐ¼ä¶ÁÈ¡Ò»¶¨³¤¶ÈµÄÐÅÏ¢ ÐÅÏ¢³¤¶ÈÎª×îÇ°ÃæµÄÒ»¸öÕûÊý
   *
   * @return byte[]¶Á³öµÄ³¤¶ÈÐÅÏ¢
   */
  public byte[] receiveMsg() throws IOException {
    DataInputStream dis = new DataInputStream(ins);
    int totalLen = dis.readInt();
    System.out.println("TotalLen" + totalLen);
    // ¶ÁÈ¡totalLen³¤¶ÈµÄÊý¾Ý
    byte[] data = new byte[totalLen - 4];
    dis.readFully(data);
    return data;
  }

  /**
   * processMsg ½ÓÊÜ·þÎñÆ÷´«À´µÄÏûÏ¢
   *
   * @throws IOException
   */
  public void processMsg() throws IOException {
    byte[] data = receiveMsg();
    // ½«Êý×é×ª»»ÎªÀà
    MsgHead recMsg = ParseTool.parseMsg(data);
    byte MsgType = recMsg.getType();

    // ¸ù¾Ý²»Í¬µÄÐÅÏ¢½øÐÐ´¦Àí
    if (MsgType == 0x04) {
      MsgChatText mct = (MsgChatText) recMsg;
      int from = mct.getSrc();
      String Msg = mct.getMsgText();
      DialogTool.ShowMessage(from, Msg);
    } else if (MsgType == 0x03) { // ¸üÐÂºÃÓÑÁÐ±í
      System.out.println("Refresh list");
      ListInfo list = packlist(recMsg);
      Figures.list.Refresh_List(list);
    }
    if (MsgType == 0x55) {
      //			System.out.println("Here");
      MsgAddFriendResp mafr = (MsgAddFriendResp) recMsg;
      byte result = mafr.getState();
      System.out.println("Add Friend Result " + result);
      if (Figures.afu != null) {
        //				System.out.println("To show Result");
        Figures.afu.showResult(result);
      }
    }
  }

  /*
   * ÏÂÁÐ´úÂë¾ùÎª²âÊÔ´úÂë
   */
  /*
   * ÓÃÓÚ²âÊÔÊÇ·ñ³É¹¦½ÓÊÕÁÐ±í
   */
  public void printList(ListInfo list) {
    System.out.println("Nick " + list.getNickName());
    System.out.print(" JK " + list.getJKNum());
    System.out.print(" Pic " + list.getPic());
    byte listCount = list.getListCount();
    System.out.println("listCount " + listCount);
    String[] listName = list.getListName();
    byte[] bodyCount = list.getBodyCount();
    int[][] bodyNum = list.getBodyNum();
    int[][] bodyPic = list.getBodypic();
    String[][] nikeName = list.getNikeName();
    byte[][] state = list.getBodyState();
    int i, j;
    for (i = 0; i < listCount; i++) {
      System.out.print("ListName " + listName[i]);
      System.out.println(" bodyCount " + bodyCount[i]);
      for (j = 0; j < bodyCount[i]; j++) {
        System.out.print(" JK " + bodyNum[i][j]);
        System.out.print(" Pic " + bodyPic[i][j]);
        System.out.print(" nikeName " + nikeName[i][j]);
        System.out.print(" State " + state[i][j]);
      }
      System.out.print("\n");
    }
  }

  /*
   * ÓÃÀ´²âÊÔ¿Í»§¶Ë
   */
  //
  //	public static void main(String[] args) throws IOException {
  //		System.out.println("²âÊÔ¿Í»§¶Ë¿ªÆô");
  //		ChatClient cc = new ChatClient("localhost", 9090);
  //		if (cc.ConnectServer()) {
  //			System.out.println("Á¬½Ó·þÎñÆ÷Íê³É");
  //			int result = cc.Login(0, "123");
  //			if (result==0){
  //				System.out.println("µÇÂ½²âÊÔ³É¹¦");
  //				cc.printList(cc.getlist());
  //				//cc.start();
  //				result = cc.addFriend(5, "ÐÂµÄÁÐ±í");
  //				System.out.println(result);
  //			} else {
  //				System.out.println("µÇÂ½Ê§°Ü");
  //			}
  //		} else {
  //			System.out.println("ÎÞ·¨Á¬½Ó·þÎñÆ÷");
  //		}
  //
  //	}

}
