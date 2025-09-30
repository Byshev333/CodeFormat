package dataBase;

import java.util.HashMap;
import java.util.Map;
import server.ServerThread;

/*
 * ÓÃÀ´±£´æ·þÎñÆ÷Ïß³ÌµÄÊý¾Ý¿â
 * ÀûÓÃHash MapÀ´±£´æ
 * Ö»ÓÐÔÚµÇÂ½ºó²Å»á¼ÇÔØÈë¸ÃÊý¾Ý¿â
 */
public class ThreadDB {
	public static Map<String, ServerThread> threadDB = new HashMap<String, ServerThread>();
}
