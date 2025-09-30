package loginUI;

import client.ChatClient;
import java.awt.Color;
import java.awt.Font;
import java.awt.event.KeyAdapter;
import java.awt.event.KeyEvent;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.awt.event.MouseMotionAdapter;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JPasswordField;
import javax.swing.JTextField;
import javax.swing.border.EmptyBorder;
import object.ExitButton;
import object.MinimizeButton;
import object.RecButton;

/**
 * LoginUI ¿Í»§¶ËÆô¶¯µÇÂ½½çÃæ ¿Í»§¶Ë³ÌÐò´ÓÕâÀï¿ªÊ¼ ÀûÓÃChatClientÁ¬½Ó·þÎñÆ÷ ÀûÓÃLoginAction¼àÌý°´¼ü
 *
 * @author He11o_Liu
 */
public class LoginUI extends JFrame {

  private int wx, wy;
  private boolean isDraging = false;
  private static final long serialVersionUID = 1L;
  private JPanel contentPane;
  private JTextField JKArea;
  private JPasswordField passwordField;

  /**
   * ¿Í»§¶Ë³ÌÐòÈë¿Ú
   *
   * @param args
   */
  public static void main(String[] args) {
    LoginUI frame = new LoginUI();
    frame.setVisible(true);
    LoginAction.LoginJF = frame;
  }

  /** ¿Í»§¶ËµÇÂ½(Æô¶¯½çÃæ) */
  public LoginUI() {
    // ÉèÖÃÎÞ±êÌâÀ¸
    setUndecorated(true);
    // ¼àÌýÊó±ê È·±£´°ÌåÄÜ¹»ÍÏ×§
    addMouseListener(
        new MouseAdapter() {
          public void mousePressed(MouseEvent e) {
            isDraging = true;
            wx = e.getX();
            wy = e.getY();
          }

          public void mouseReleased(MouseEvent e) {
            isDraging = false;
          }
        });
    addMouseMotionListener(
        new MouseMotionAdapter() {
          public void mouseDragged(MouseEvent e) {
            if (isDraging) {
              int left = getLocation().x;
              int top = getLocation().y;
              setLocation(left + e.getX() - wx, top + e.getY() - wy);
            }
          }
        });

    setBounds(100, 100, 439, 369);
    setLocationRelativeTo(null);
    contentPane = new JPanel();
    contentPane.setBackground(Color.DARK_GRAY);
    contentPane.setBorder(new EmptyBorder(5, 5, 5, 5));
    setResizable(false);
    setContentPane(contentPane);
    contentPane.setLayout(null);

    JLabel lblUserName = new JLabel("JKNumber");
    lblUserName.setForeground(Color.WHITE);
    lblUserName.setFont(new Font("Microsoft JhengHei Light", Font.PLAIN, 25));
    lblUserName.setBounds(37, 170, 126, 27);
    contentPane.add(lblUserName);

    // ÉèÖÃ×ÔÖÆ°´Å¥
    ExitButton eb = new ExitButton();
    int windowWeith = this.getWidth();
    eb.setBounds(windowWeith - 4 - 40, 0, 40, 30);
    contentPane.add(eb);
    MinimizeButton mb = new MinimizeButton(this);
    mb.setBounds(windowWeith - 4 - 80, 0, 40, 30);
    contentPane.add(mb);

    JLabel lblPassword = new JLabel("PassWord");
    lblPassword.setForeground(Color.WHITE);
    lblPassword.setFont(new Font("Microsoft JhengHei Light", Font.PLAIN, 25));
    lblPassword.setBounds(37, 215, 126, 27);
    contentPane.add(lblPassword);

    //	ÉèÖÃ¼àÌýÆ÷£¬ÓÃÓÚ¼àÌý°´¼üÊÂ¼þ
    LoginAction la = new LoginAction();

    JKArea = new JTextField();
    JKArea.setFont(new Font("Microsoft JhengHei Light", Font.PLAIN, 25));
    JKArea.setBounds(170, 167, 219, 35);
    JKArea.setBorder(null);
    contentPane.add(JKArea);
    JKArea.setColumns(10);
    la.setUsername(JKArea);
    // ÏÞÖÆÖ»ÄÜÊäÈëÊý×Ö
    JKArea.addKeyListener(
        new KeyAdapter() {
          public void keyTyped(KeyEvent e) {
            int keyChar = e.getKeyChar();
            if (keyChar >= KeyEvent.VK_0 && keyChar <= KeyEvent.VK_9) {
            } else {
              e.consume(); // ¹Ø¼ü£¬ÆÁ±Îµô·Ç·¨ÊäÈë
            }
          }
        });

    JLabel lblv = new JLabel("Login System");
    lblv.setForeground(Color.WHITE);
    lblv.setBackground(Color.WHITE);
    lblv.setFont(new Font("Microsoft JhengHei Light", Font.PLAIN, 58));
    lblv.setBounds(37, 60, 357, 80);
    contentPane.add(lblv);

    RecButton Login = new RecButton("Login");
    Login.setBounds(225, 285, 170, 40);
    contentPane.add(Login);
    Login.setFocusPainted(false); // ÉèÖÃ²»Òª½¹µã£¨ÎÄ×ÖµÄ±ß¿ò£©
    Login.addActionListener(la);

    passwordField = new JPasswordField();
    passwordField.setBounds(170, 212, 219, 35);
    passwordField.setBorder(null);
    passwordField.setFont(new Font("Microsoft JhengHei Light", Font.PLAIN, 30));
    passwordField.setColumns(10);
    contentPane.add(passwordField);
    la.setPassword(passwordField);

    RecButton register = new RecButton("Register");
    register.setBounds(37, 285, 170, 40);
    contentPane.add(register);
    register.addActionListener(la);

    JLabel label = new JLabel("Chat Room");
    label.setForeground(Color.WHITE);
    label.setFont(new Font("Microsoft JhengHei Light", Font.PLAIN, 20));
    label.setBounds(37, 20, 165, 35);
    contentPane.add(label);

    // ÀûÓÃChatClientÁ¬½Ó·þÎñÆ÷
    ChatClient cc = new ChatClient("localhost", 9090);
    if (!cc.ConnectServer()) {
      JOptionPane.showMessageDialog(null, "ÎÞ·¨Á¬½Ó·þÎñÆ÷", "´íÎó", JOptionPane.ERROR_MESSAGE);
      System.exit(0);
    }
    la.setCc(cc);
  }
}
