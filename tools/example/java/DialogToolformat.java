package tools;

import chatUI.DialogUI;
import dataBase.DialogDB;
import dataBase.Figures;
import dataBase.UserInfo;
import java.io.IOException;

/*
 * Õâ¸ö¹¤¾ßÖ÷Òª´¦Àí»á»°Ïà¹Ø¹¦ÄÜ
 * 1.ÏÔÊ¾ÏûÏ¢
 * 2.·¢ËÍÏûÏ¢
 */
public class DialogTool {

  /*
   * Õâ¸ö·½·¨ÓÃÀ´ÏÔÊ¾ÏûÏ¢
   * @param from ·¢ËÍÕßJKºÅ
   * @param msg ÎÄ±¾ÄÚÈÝ
   */
  public static void ShowMessage(int from, String msg) {
    /*
     * ÕÒµ½ÊÇ·ñ´ò¿ªÁËÓÚÊÇ¶Ô»°µÄ¶Ô»°UI
     */
    if (DialogDB.dialogDB.containsKey(String.valueOf(from))) {
      /*
       * ÓÐµÄ»°
       */
      DialogUI dialog = DialogDB.dialogDB.get(String.valueOf(from));
      dialog.ShowMsg(msg);
      // dialog.LetsShack();
    } else {
      /*
       * Ã»ÓÐµÄ»° A new Msg
       */
      // Figures.list.Hav_Mem_Msg(from);
      /*
       * Ö±½Óµ¯³ö´°¿Ú
       */
      UserInfo user = Figures.list.findUserByJK(from);
      // System.out.println("New MSG From"+user.getNickName());
      DialogUI dialog = new DialogUI(user.getNickName(), user.getPic(), from);
      DialogRegDelTool.RegDialog(from, dialog);
      dialog.ShowMsg(msg);
      dialog.LetsShack();
    }
  }

  /*
   * Õâ¸ö·½·¨ÓÃÀ´·¢ËÍÏûÏ¢
   * @param to ·¢ËÍ¸øµÄÈËµÄJKºÅ
   * @param msg ·¢ËÍµÄÐÅÏ¢
   * @param cc ×Ü·þÎñChatClient
   */
  public static void SendMessage(int to, String msg) {

    /*
     * ·¢ËÍÐÅÏ¢
     */
    try {
      Figures.cc.sendMsg(to, msg);
      System.out.println("·¢ËÍÏûÏ¢³É¹¦");
    } catch (IOException e) {
      System.out.println("·¢ËÍÏûÏ¢Ê§°Ü");
      e.printStackTrace();
    }
  }
}
