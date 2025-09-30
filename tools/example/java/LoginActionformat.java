package loginUI;

import client.ChatClient;
import dataBase.Figures;
import friendListUI.FriendListUI;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JOptionPane;
import javax.swing.JPasswordField;
import javax.swing.JTextField;

/**
 * LoginAction µÇÂ½ÆÚ¼ä°´¼ü¼àÌýÆ÷ µÇÂ½ºÍ×¢²á¶¼¹«ÓÃ´Ë¼àÌýÆ÷ ÓÃÒÔ¼àÌýÈý¸ö°´Å¥
 * ÊµÏÖµÇÂ½¡¢×¢²á¡¢Ìá½»×¢²áÐÅÏ¢µÄ¹¦ÄÜ
 *
 * @author He11o_Liu
 */
public class LoginAction implements ActionListener {

  private JTextField userid_field; // Login½çÃæµÄIDºÅ
  private JPasswordField password_field; // Login½çÃæµÄÃÜÂë
  //	private JTextField NikeName;// Register½çÃæµÄêÇ³Æ
  //	private JTextField Rpassword;// Register½çÃæµÄÃÜÂë
  private ChatClient cc; // LoginUI´«¹ýÀ´µÄÓÃÓÚÁ¬½Ó·þÎñÆ÷µÄChatClient
  private boolean is_Registering = false; // Õâ¸ö²ÎÊýÓÃÓÚÅÐ¶ÏÊÇ·ñÒÑ¾­´ò¿ªÁË×¢²á½çÃæ
  public static JFrame LoginJF; // µÇÂ½½çÃæÒÔ¼°×¢²á½çÃæµÄJF ÓÃÓÚ¹Ø±Õ´°¿Ú

  public ChatClient getCc() {
    return cc;
  }

  public void setCc(ChatClient cc) {
    this.cc = cc;
  }

  public JTextField getUsername() {
    return userid_field;
  }

  public void setUsername(JTextField username) {
    this.userid_field = username;
  }

  public JPasswordField getPassword() {
    return password_field;
  }

  public void setPassword(JPasswordField password) {
    this.password_field = password;
  }

  public boolean isIs_Registering() {
    return is_Registering;
  }

  public void setIs_Registering(boolean is_Registering) {
    this.is_Registering = is_Registering;
  }

  /** °´¼ü¼àÌýÆ÷ */
  @Override
  public void actionPerformed(ActionEvent e) {
    JButton jb = (JButton) e.getSource();
    // Èô°´ÏÂµÄ°´¼üÎªµÇÂ½
    if (jb.getText().equals("Login")) {
      int userid = Integer.valueOf(userid_field.getText());
      if (userid_field.getText().equals("")) { // ÈôÊäÈëIDºÅÎª¿Õ
        JOptionPane.showMessageDialog(null, "ID²»Îª¿Õ", "Error", JOptionPane.ERROR_MESSAGE);
      } else {
        String password = new String(password_field.getPassword());
        if (password.equals(""))
          JOptionPane.showMessageDialog(null, "ÃÜÂë²»Îª¿Õ", "Error", JOptionPane.ERROR_MESSAGE);
        else {
          int result = cc.Login(userid, password);
          if (result == 0) { // ÈôÃÜÂëÕýÈ·
            Figures.cc = cc;
            new FriendListUI();
            LoginJF.dispose();
          } else if (result == 1) { // ÈôÃÜÂë´íÎó
            JOptionPane.showMessageDialog(
                null, "ÓÃ»§Ãû»òÃÜÂë´íÎó", "Error", JOptionPane.ERROR_MESSAGE);
            password_field.setText("");
          } else if (result == 2) {
            JOptionPane.showMessageDialog(
                null, "¸ÃÓÃ»§ÒÑ¾­µÇÂ½", "Error", JOptionPane.ERROR_MESSAGE);
            password_field.setText("");
            userid_field.setText("");
          }
        }
      }
    }
    // Èô°´ÏÂµÄ°´¼üÎª×¢²á°´¼ü
    else if (jb.getText().equals("Register")) {
      // System.out.println("One click");
      if (!is_Registering) {
        new RegisterUI(this, cc); // ½«µ±Ç°¼àÌýÆ÷´«¹ýÈ¥
        is_Registering = true;
      }
    }
  }
}
