package tools;

import dataBase.ThreadDB;
import server.ServerThread;

/*
 * Õâ¸ö¹¤¾ß°üº¬ÒÔÏÂ¹¦ÄÜ
 * 1.½«µÇÂ½µÄ¿Í»§¶ÔÓ¦µÄÏß³Ì±£´æµ½Ïß³ÌÊý¾Ý¿â
 * 2.½«ÏÂÏßµÄ¿Í»§¶ÔÓ¦µÄÏß³Ì´ÓÊý¾Ý¿âÖÐÉ¾³ý
 */
public class ThreadRegDelTool {
	// ×¢²áµ½Ïß³ÌÊý¾Ý¿â
	public static void RegThread(ServerThread thread) {
		ThreadDB.threadDB.put(String.valueOf(thread.getUserJK()), thread);
	}

	// ´ÓÏß³ÌÊý¾Ý¿âÖÐ¼äÉ¾³ý
	public static void DelThread(int UserJK) {
//		System.out.println("Del JK");
		ThreadDB.threadDB.remove(String.valueOf(UserJK));
	}

}
