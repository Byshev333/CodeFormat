package tools;

import chatUI.DialogUI;
import dataBase.DialogDB;

/*
 * Õâ¸ö¹¤¾ßÓÃÓÚ´ÓÏòÊý¾Ý¿âÖÐ×¢²á»òÕßÉ¾³ý»á»°´°¿Ú
 */
public class DialogRegDelTool {
	/*
	 * ÏòÊý¾Ý¿âÖÐ×¢²áDialogUI
	 */
	public static void RegDialog(int JKNum,DialogUI dialog){
		DialogDB.dialogDB.put(String.valueOf(JKNum), dialog);
	}
	/*
	 * ´ÓÊý¾Ý¿âÖÐÉ¾³ýDialogUI
	 */
	public static void DelDialog(int JKNum){
		DialogDB.dialogDB.remove(String.valueOf(JKNum));
	}
}
