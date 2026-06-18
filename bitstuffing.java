import java.io.IOException;
import java.io.InputStreamReader;

public class bitstuffing {
    public static void main(String args[]) throws IOException
    {
        System.out.println("enter the binary message");
        bufferedReader br=new bufferedReader(new InputStreamReader(System.in));
        String str=br.readline();
        String res=new String();
        int count=0;
        for(int i=0;i<str.length();i++)
        {
            System.out.println(str.charAt(i));
            if(str.charAt(i)!='1'&&str.charAt(i)!='0')
            {
                System.out.println("enter binary values");

            }
        }
    }
    
}
