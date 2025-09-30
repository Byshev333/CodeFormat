package msg;

/*
 * ·þÎñÆ÷Ó¦´ð×¢²á×´Ì¬ÏûÏ¢Ìå
 */
public class MsgRegResp extends MsgHead {
	private byte state;

	public byte getState() {
		return state;
	}

	public void setState(byte state) {
		this.state = state;
	}

}
